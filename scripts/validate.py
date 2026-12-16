from pathlib import Path
import re
import sys
import tomllib
import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

errors = []


EXCLUDED_PARTS = {".git", ".agent-toolkit", "node_modules", "dist", ".venv", "__pycache__"}


def fail(message):
    errors.append(message)


def load_yaml(path):
    try:
        with path.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle)
    except Exception as exc:
        fail(f"{path.relative_to(ROOT)}: invalid YAML: {exc}")
        return None


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(f"{path.relative_to(ROOT)}: unterminated YAML frontmatter")
        return None, text
    raw = text[4:end]
    try:
        data = yaml.safe_load(raw)
    except Exception as exc:
        fail(f"{path.relative_to(ROOT)}: invalid frontmatter YAML: {exc}")
        return None, text
    if not isinstance(data, dict):
        fail(f"{path.relative_to(ROOT)}: frontmatter must be a mapping")
        return None, text
    return data, text


def validate_skill(path):
    data, text = parse_frontmatter(path)
    if data is None:
        return
    name = data.get("name")
    description = data.get("description")
    compatibility = data.get("compatibility")
    metadata = data.get("metadata")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name) or len(name) > 64:
        fail(f"{path.relative_to(ROOT)}: invalid skill name")
    elif path.parent.name != name:
        fail(f"{path.relative_to(ROOT)}: skill name must match parent directory")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        fail(f"{path.relative_to(ROOT)}: invalid skill description")
    if compatibility is not None and (not isinstance(compatibility, str) or not compatibility.strip() or len(compatibility) > 500):
        fail(f"{path.relative_to(ROOT)}: invalid compatibility field")
    if metadata is not None:
        if not isinstance(metadata, dict):
            fail(f"{path.relative_to(ROOT)}: metadata must be a mapping")
        else:
            for key, value in metadata.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    fail(f"{path.relative_to(ROOT)}: metadata keys and values must be strings")
    line_count = len(text.splitlines())
    if line_count > 500:
        fail(f"{path.relative_to(ROOT)}: {line_count} lines exceeds the 500-line skill limit")


def validate_toml_files():
    for path in ROOT.rglob("*.toml"):
        if not any(part in path.parts for part in EXCLUDED_PARTS):
            try:
                with path.open("rb") as handle:
                    tomllib.load(handle)
            except Exception as exc:
                fail(f"{path.relative_to(ROOT)}: invalid TOML: {exc}")


def validate_yaml_files():
    for path in ROOT.rglob("*.yaml"):
        if not any(part in path.parts for part in EXCLUDED_PARTS):
            load_yaml(path)
    for path in ROOT.rglob("*.yml"):
        if not any(part in path.parts for part in EXCLUDED_PARTS):
            load_yaml(path)


def validate_catalog():
    path = ROOT / "catalog" / "catalog.yaml"
    data = load_yaml(path)
    if not isinstance(data, dict):
        return {}
    ids = {}
    for group in ["skills", "workflows", "rules", "agents", "prompts", "knowledge", "evals", "profiles", "adapters", "forms", "templates", "apps"]:
        entries = data.get(group, [])
        if not isinstance(entries, list):
            fail(f"catalog/catalog.yaml: {group} must be a list")
            continue
        group_ids = set()
        for entry in entries:
            if not isinstance(entry, dict):
                fail(f"catalog/catalog.yaml: invalid entry in {group}")
                continue
            artifact_id = entry.get("id")
            artifact_path = entry.get("path")
            if not isinstance(artifact_id, str) or not NAME_RE.fullmatch(artifact_id):
                fail(f"catalog/catalog.yaml: invalid id in {group}: {artifact_id}")
                continue
            if artifact_id in group_ids:
                fail(f"catalog/catalog.yaml: duplicate {group} id {artifact_id}")
            group_ids.add(artifact_id)
            if not isinstance(artifact_path, str) or not (ROOT / artifact_path).exists():
                fail(f"catalog/catalog.yaml: missing path for {artifact_id}: {artifact_path}")
        ids[group] = group_ids
    expected = {
        "skills": {path.parent.relative_to(ROOT).as_posix() for path in (ROOT / "skills").glob("*/SKILL.md")},
        "workflows": {path.relative_to(ROOT).as_posix() for path in (ROOT / "workflows").rglob("WORKFLOW.md")},
        "rules": {path.relative_to(ROOT).as_posix() for path in (ROOT / "rules").rglob("*.md")},
        "agents": {path.relative_to(ROOT).as_posix() for path in (ROOT / "agents").rglob("AGENT.md")},
        "prompts": {path.relative_to(ROOT).as_posix() for path in (ROOT / "prompts").glob("*.md")},
        "knowledge": {path.relative_to(ROOT).as_posix() for path in (ROOT / "knowledge").rglob("*.md")},
        "evals": {path.relative_to(ROOT).as_posix() for path in (ROOT / "evals").rglob("cases.yaml")},
        "profiles": {path.relative_to(ROOT).as_posix() for path in (ROOT / "profiles").glob("*.yaml")},
        "forms": {path.relative_to(ROOT).as_posix() for path in (ROOT / "forms").glob("*.md")},
        "templates": {path.relative_to(ROOT).as_posix() for path in (ROOT / "templates" / "documents").glob("*.md")},
        "apps": {path.relative_to(ROOT).as_posix() for path in (ROOT / "web-app").iterdir() if path.is_dir()},
    }
    for group, expected_paths in expected.items():
        registered_paths = {entry.get("path") for entry in data.get(group, []) if isinstance(entry, dict)}
        missing = sorted(expected_paths - registered_paths)
        for artifact_path in missing:
            fail(f"catalog/catalog.yaml: unregistered {group} artifact {artifact_path}")
    validate_dependencies(ids, data)
    return ids


def validate_dependencies(ids, catalog_data):
    for group, entries in catalog_data.items():
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            entry_id = entry.get("id", "?")
            for dep_field in ["dependencies", "optional_dependencies"]:
                deps = entry.get(dep_field)
                if deps is None:
                    continue
                if not isinstance(deps, dict):
                    fail(f"catalog/catalog.yaml: {entry_id} {dep_field} must be a mapping")
                    continue
                for target_group, dep_ids in deps.items():
                    if not isinstance(dep_ids, list):
                        fail(f"catalog/catalog.yaml: {entry_id} {dep_field}.{target_group} must be a list")
                        continue
                    if dep_field == "dependencies":
                        valid_ids = ids.get(target_group, set())
                        valid_ids_lower = {x.lower() for x in valid_ids}
                        for dep_id in dep_ids:
                            if not isinstance(dep_id, str):
                                fail(f"catalog/catalog.yaml: {entry_id} {dep_field}.{target_group} contains non-string item")
                                continue
                            if dep_id not in valid_ids and dep_id.lower() not in valid_ids_lower:
                                fail(f"catalog/catalog.yaml: {entry_id} required dependency not found: {target_group}.{dep_id}")


def validate_profiles(ids):
    mapping = {
        "rules": "rules",
        "skills": "skills",
        "workflows": "workflows",
        "agents": "agents",
        "prompts": "prompts",
        "knowledge": "knowledge",
        "forms": "forms",
        "templates": "templates",
    }
    for path in (ROOT / "profiles").glob("*.yaml"):
        data = load_yaml(path)
        if not isinstance(data, dict):
            continue
        for field, group in mapping.items():
            values = data.get(field, [])
            if not isinstance(values, list):
                fail(f"{path.relative_to(ROOT)}: {field} must be a list")
                continue
            group_ids = ids.get(group, set())
            group_ids_lower = {x.lower() for x in group_ids}
            for value in values:
                if not isinstance(value, str):
                    fail(f"{path.relative_to(ROOT)}: {field} items must be strings")
                    continue
                if value not in group_ids and value.lower() not in group_ids_lower:
                    fail(f"{path.relative_to(ROOT)}: unknown {field} reference {value}")


def validate_execution_graphs(ids):
    path = ROOT / "catalog" / "execution-graphs.yaml"
    data = load_yaml(path)
    name = path.relative_to(ROOT)
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        fail(f"{name}: expected execution graph schema version 1")
        return

    for group in ("skills", "workflows"):
        graphs = data.get(group)
        if not isinstance(graphs, dict) or set(graphs) != ids.get(group, set()):
            fail(f"{name}: {group} graph IDs must match the catalog")
            continue
        for graph_id, graph in graphs.items():
            validate_execution_graph(f"{name}: {group}.{graph_id}", graph, ids)


def validate_execution_graph(location, graph, ids):
    node_kinds = {"entry", "stage", "decision", "specialist", "verification", "output", "limited"}
    edge_kinds = {"sequence", "conditional", "feedback", "coordination"}
    nodes = graph.get("nodes") if isinstance(graph, dict) else None
    edges = graph.get("edges") if isinstance(graph, dict) else None
    if not isinstance(nodes, list) or not nodes or not isinstance(edges, list) or not edges:
        fail(f"{location}: expected nodes and transitions")
        return

    predecessors = {}
    entry_ids = []
    for node in nodes:
        if not isinstance(node, dict):
            fail(f"{location}: expected a node mapping")
            continue
        node_id = node.get("id")
        kind = node.get("kind")
        if not isinstance(node_id, str) or not NAME_RE.fullmatch(node_id) or node_id in predecessors:
            fail(f"{location}: invalid or duplicate node ID {node_id!r}")
            continue
        predecessors[node_id] = set()
        if kind == "entry":
            entry_ids.append(node_id)
        if not isinstance(kind, str) or kind not in node_kinds or any(not isinstance(node.get(key), str) or not node[key].strip()
                                        for key in ("title", "detail")):
            fail(f"{location}: invalid node kind, title or detail for {node_id}")
        for field, group in (("agent", "agents"), ("skill", "skills"), ("workflow", "workflows")):
            reference = node.get(field)
            if reference is not None and (not isinstance(reference, str) or reference not in ids.get(group, set())):
                fail(f"{location}: unknown {field} reference {reference!r} on {node_id}")

    if len(entry_ids) != 1 or not isinstance(nodes[0], dict) or nodes[0].get("id") != entry_ids[0]:
        fail(f"{location}: expected one entry as the first node")
        return

    transitions = set()
    for edge in edges:
        if not isinstance(edge, dict):
            fail(f"{location}: expected a transition mapping")
            continue
        origin, target, kind, label = (edge.get(key) for key in ("from", "to", "kind", "label"))
        if not all(isinstance(value, str) for value in (origin, target, kind)):
            fail(f"{location}: expected transition IDs and kind")
            continue
        if origin not in predecessors or target not in predecessors or kind not in edge_kinds:
            fail(f"{location}: invalid transition {origin} to {target} ({kind})")
            continue
        if (label is not None or kind in {"conditional", "feedback"}) and (not isinstance(label, str) or not label.strip()):
            fail(f"{location}: expected a condition or return trigger for {origin} to {target}")
            continue
        transition = (origin, target, kind, label)
        if transition in transitions:
            fail(f"{location}: duplicate transition {origin} to {target}")
        transitions.add(transition)
        if kind != "feedback":
            predecessors[target].add(origin)

    roots = {node for node, parents in predecessors.items() if not parents}
    if roots != set(entry_ids):
        fail(f"{location}: each node must be reachable through forward transitions from the entry")
        return
    visited = set()
    while roots:
        visited.update(roots)
        roots = {node for node, parents in predecessors.items() if node not in visited and parents <= visited}
    if len(visited) != len(predecessors):
        fail(f"{location}: forward transitions contain a cycle; mark return transitions as feedback")


def main():
    skill_paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skill_paths:
        fail("No skills found")
    for path in skill_paths:
        validate_skill(path)
    validate_yaml_files()
    validate_toml_files()
    ids = validate_catalog()
    validate_profiles(ids)
    validate_execution_graphs(ids)
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: validated {len(skill_paths)} skills and repository metadata")
    return 0


if __name__ == "__main__":
    sys.exit(main())
