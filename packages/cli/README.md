# @agent-toolkit-core/cli

The official npm distribution and CLI for **Agent Toolkit** — reusable engineering procedures, skills, workflows, specialist agents, and companion applications for AI coding assistants.

## Supported Coding Assistants

- **Anthropic Claude Code CLI** (`claude-code`)
- **OpenAI Codex CLI** (`codex`)
- **Cursor IDE** (`cursor`)
- **Google Gemini CLI** (`gemini-cli`)
- **GitHub Copilot** (`github-copilot`)
- **OpenCode CLI** (`opencode`)
- **Google Antigravity 2.0** (`antigravity`)

## Prerequisites

- **CLI Installer:** Requires **Node.js >= 20.0.0** (zero third-party npm runtime dependencies).
- **Optional Runtime Helpers:** Running bundled validation/export scripts (`scripts/career/plan_store.py`, `web-app/career/scripts/export_snapshot.py`, and skill validators under `.agent-toolkit/scripts/`) requires **Python >= 3.10**. Browser viewers work offline without Python.

## Usage

Run directly with `npx`:

```bash
# List all available skills, profiles, and supported adapters
npx @agent-toolkit-core/cli list

# Inspect capability details and required resources
npx @agent-toolkit-core/cli inspect --skill code-review
npx @agent-toolkit-core/cli inspect --profile software-engineering

# Preview installation plan without modifying files (dry-run)
npx @agent-toolkit-core/cli plan --skill code-review --adapter claude-code

# Install a standalone skill or profile into current project
npx @agent-toolkit-core/cli install --skill code-review --adapter claude-code
npx @agent-toolkit-core/cli install --profile software-engineering --adapter cursor

# Install into a specific project directory
npx @agent-toolkit-core/cli install --skill career --adapter claude-code --into ./my-project

# Include all optional dependencies
npx @agent-toolkit-core/cli install --profile software-engineering --adapter claude-code --all-optional

# Validate installed project integrity
npx @agent-toolkit-core/cli doctor
npx @agent-toolkit-core/cli doctor --into ./my-project

# Install and launch local companion viewers
npx @agent-toolkit-core/cli install --skill career --adapter claude-code
npx @agent-toolkit-core/cli open career
npx @agent-toolkit-core/cli open visualize
```

## Safety & Data Protection

- **Conflict-Safe Defaults:** Pre-existing unmanaged files and locally modified managed files abort installation by default. Supported `--on-conflict` policies are `abort`, `replace` (creating backups under `.agent-toolkit/backups/`), and `keep`.
- **Symlink & Traversal Containment:** Installation and `doctor` checks reject parent traversal, unsafe manifest paths, symbolic links, and Windows junctions resolving outside the target workspace.
- **Managed Blocks Only:** Assistant entrypoint files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursor/rules/agent-toolkit.mdc`, `.github/copilot-instructions.md`) preserve custom user instructions outside the managed block markers.
- **User Data Isolation:** Generated career plans, resumes, and architecture graphs stay strictly in user space; upgrading capabilities never touches user records.
- **Offline After Retrieval:** Once fetched from the npm registry, CLI installation and companion viewers make zero external network calls, zero telemetry, and zero model invocations during setup.

## License

MIT © 2026 Naresh.B.A
