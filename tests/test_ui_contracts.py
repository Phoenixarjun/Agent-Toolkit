from pathlib import Path
import re
import tomllib
import unittest

import yaml

from scripts import bundle, install, run_eval

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge/ui-ux"
TARGET = ROOT / "dist" / "ui-plan-only"


class UiContractTests(unittest.TestCase):
    def test_installed_role_contracts(self):
        plan = install.build_installation_plan(TARGET, adapter="codex", profile_id="ui-ux")
        files = {item.rel_destination: item for item in plan.files}
        agents = [a for a in plan.artifacts if a.group == "agents"]
        self.assertEqual(len(agents), 10)
        self.assertEqual(len([a for a in plan.artifacts if a.group == "knowledge"]), 42)
        for agent in agents:
            role = tomllib.loads(files[f".codex/agents/{agent.id}.toml"].content)
            self.assertEqual(role["name"], agent.id)
            self.assertTrue(role["description"].strip())
            trusted = ".agent-toolkit/" + agent.canonical_path
            self.assertIn(trusted, files)
            self.assertIn(trusted, role["developer_instructions"])
            self.assertNotIn("instructions", role)
        self.assertFalse(any("/evals/" in path for path in files))
        self.assertNotIn("layout-patterns-analysis", install.generate_managed_entrypoint(
            install.ADAPTER_SPECS["codex"], TARGET, plan.artifacts
        ))

    def test_scoped_rule_and_subagent_frontmatter(self):
        for adapter in ("cursor", "antigravity"):
            plan = install.build_installation_plan(TARGET, adapter=adapter, profile_id="ui-ux")
            spec = install.ADAPTER_SPECS[adapter]
            roles = [f for f in plan.files if f.rel_destination.startswith(spec.agent_root + "/")
                     and f.rel_destination != spec.entrypoint_file]
            self.assertEqual(len(roles), 10)
            for role in roles:
                data = yaml.safe_load(role.content.split("---\n", 2)[1])
                self.assertTrue(data["description"])
                if adapter == "cursor":
                    self.assertNotIn("globs", data)
                    self.assertFalse(data["alwaysApply"])
                else:
                    self.assertIs(data["mainAgent"], False)
                    self.assertIs(data["subagent"], True)

    def test_required_dependencies_and_optional_renderer(self):
        for skill in ("ui-ux-design", "web-3d-engineering"):
            for adapter in install.ADAPTER_SPECS:
                with self.subTest(skill=skill, adapter=adapter):
                    plan = install.build_installation_plan(TARGET, adapter=adapter, skill_id=skill)
                    paths = {f.rel_destination: f for f in plan.files}
                    entry = paths[f"{install.ADAPTER_SPECS[adapter].preferred_skill_root}/{skill}/SKILL.md"]
                    self.assertIn(".agent-toolkit/knowledge/ui-ux/", entry.content)
                    self.assertNotIn(".agent-toolkit/.agent-toolkit/", entry.content)
                    if skill == "ui-ux-design":
                        self.assertIn(".agent-toolkit/scripts/ui_probe.py", paths)
                        self.assertIn(".agent-toolkit/knowledge/ui-ux/design-criticism.md", paths)
                        self.assertIn(".agent-toolkit/knowledge/ui-ux/layout-patterns-analysis.md", paths)
                        self.assertIn(".agent-toolkit/workflows/ui-design-build-review/WORKFLOW.md", paths)
                        self.assertNotIn(".agent-toolkit/skills/web-3d-engineering/SKILL.md", paths)
                    else:
                        self.assertIn(".agent-toolkit/knowledge/ui-ux/web-3d-reasoning.md", paths)
                        self.assertNotIn(".agent-toolkit/skills/ui-ux-design/SKILL.md", paths)

    def test_canonical_probe_and_critic(self):
        plan = bundle.build_canonical_plan(TARGET, skill_id="ui-ux-design", selected_optionals={"ui-critic"})
        paths = {f.rel_destination for f in plan.files}
        self.assertIn(".agent-toolkit/scripts/ui_probe.py", paths)
        self.assertIn(".agent-toolkit/agents/ui-ux-design/ui-critic/AGENT.md", paths)
        self.assertIn(".agent-toolkit/knowledge/ui-ux/design-criticism.md", paths)

    def test_pattern_ids_and_indexes(self):
        families = {
            "layout-patterns": ["layout-patterns-*.md", "layout-primitives.md"],
            "visual-style-index": ["visual-styles-*.md"],
            "motion-pattern-index": ["motion-patterns-*.md"],
            "cinematic-pattern-index": ["cinematic-patterns-*.md"],
            "web-3d-pattern-index": ["web-3d-patterns-*.md"],
            None: ["color-craft.md", "typography-craft.md", "visual-detail-craft.md"],
        }
        pattern = r"\b(?:[A-Z][0-9]{2}|[A-Z0-9]+-[0-9]{2})\b"
        all_ids = []
        for index, globs in families.items():
            ids = []
            for glob in globs:
                for path in KNOWLEDGE.glob(glob):
                    ids.extend(re.findall(r"^\| (" + pattern + ")", path.read_text(encoding="utf-8"), re.M))
            if index:
                content = (KNOWLEDGE / f"{index}.md").read_text(encoding="utf-8")
                self.assertEqual(set(ids), set(re.findall(pattern, content)), index)
            all_ids.extend(ids)
        self.assertEqual(len(all_ids), 287)
        self.assertEqual(len(set(all_ids)), len(all_ids))

    def test_references_and_handoffs(self):
        profile = install.get_profiles()["ui-ux"]
        catalog = install.get_catalog()
        artifacts = install.resolve_dependencies(catalog, profile_data=profile)[0]
        published = set()
        for artifact in artifacts:
            path = ROOT / artifact.canonical_path
            published.update(path.rglob("*.md") if path.is_dir() else [path])
        for path in published:
            text = path.read_text(encoding="utf-8")
            for block in re.findall(r"```yaml\n(.*?)\n```", text, re.S):
                self.assertIsInstance(yaml.safe_load(block), (dict, list), path)
            for ref in re.findall(r"`((?:agents|skills|knowledge|workflows|templates|rules)/[\w./-]+\.md)`", text):
                if ref != "skills/grill-me/SKILL.md":
                    self.assertIn(ROOT / ref, published, path)
        layout = (ROOT / "agents/ui-ux-design/layout-architect/AGENT.md").read_text(encoding="utf-8")
        self.assertNotIn("Web 3D engineering is not supplied", layout)
        self.assertIn("Web 3D Engineer", layout)
        workflow = (ROOT / "workflows/ui-design-build-review/WORKFLOW.md").read_text(encoding="utf-8")
        self.assertLess(workflow.index("### Read-only audit route"), workflow.index("### Stage 2"))
        self.assertIn("Stage 5 and the observation portion of Stage 6", workflow)
        shared = (ROOT / "skills/ui-ux-design/references/verification-contract.md").read_text(encoding="utf-8")
        self.assertIn("never dispatches a reviewer itself", shared)
        self.assertEqual(len(run_eval.load_suite("ui-ux-design").cases), 100)
        self.assertEqual(len(run_eval.load_suite("product-showcase").cases), 26)
