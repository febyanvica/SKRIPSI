# kimi-cli

> **Status: Archived.** This repository is the legacy Python Kimi CLI and is no longer maintained. Use **Kimi Code CLI** instead: <https://github.com/MoonshotAI/kimi-code>.
>
> Migration guide: <https://moonshotai.github.io/kimi-code/en/guides/migration>

---

## Project Description

`kimi-cli` is a Python CLI agent for software engineering workflows. According to `AGENTS.md`, it supports an interactive shell UI, an ACP server mode for IDE integrations, and MCP tool loading.

The package metadata declares the project as archived:

- `description` in `pyproject.toml`: *"[Archived] Legacy Python Kimi CLI, no longer maintained. Use Kimi Code CLI instead: https://github.com/MoonshotAI/kimi-code"*
- `classifiers`: `Development Status :: 7 - Inactive`

> **Security notice (from `SECURITY.md`):** This project has been archived and is no longer maintained. **No version of Kimi CLI (Python), kosong, pykaos, or kimi-sdk receives security updates.**

---

## Prerequisites

- **Python `>=3.12`** (declared in `requires-python` in `pyproject.toml`)
- Tooling is configured for Python **3.14** (`[tool.pyright] pythonVersion = "3.14"`, `[tool.ty.environment] python-version = "3.14"`)
- **uv** is the package manager and build tool (`build-system` uses `uv_build>=0.8.5,<0.10.0`)
- **Node.js / npm** is required for web/vis frontend formatting and checks (see `Makefile` targets `format-web`, `check-web`)
- **ripgrep** is required by the Nix package wrapper (`buildInputs = [ ripgrep ]` in `flake.nix`)
- PyInstaller is used for standalone binaries (dev dependency `pyinstaller==6.18.0`)

---

## Installation

### From PyPI (package name `kimi-cli`, version `1.52.0`)

```bash
pip install kimi-cli
```

> Note: the package is archived/inactive; the metadata directs users to Kimi Code CLI instead.

### Development setup (workspace)

The repository is a `uv` workspace with members:

```
packages/kosong
packages/kaos
packages/kimi-code
sdks/kimi-sdk
```

From the `Makefile`:

```bash
make prepare
```

which runs `download-deps`, installs `prek`, and syncs dependencies:

```bash
uv sync --frozen --all-extras --all-packages
```

### Install scripts

The repository provides:

- `scripts/install.sh`
- `scripts/install.ps1`

(Their exact behavior cannot be determined from the provided source.)

### Nix

A `flake.nix` is provided, exposing a `kimi-cli` package and a `default` package, with `formatter = nixfmt-tree`.

---

## Usage

### CLI entry points

From `[project.scripts]` in `pyproject.toml`:

| Command | Entry point |
|---|---|
| `kimi` | `kimi_cli.__main__:main` |
| `kimi-cli` | `kimi_cli.__main__:main` |

`kimi-code` is also declared as a script in `packages/kimi-code/pyproject.toml`:

```toml
[project.scripts]
kimi-code = "kimi_code:main"
```

### Programmatic usage

From `src/kimi_cli/app.py`, the main programmatic entrypoint is `KimiCLI.create(...)`:

```python
from kimi_cli.app import KimiCLI
from kimi_cli.session import Session

session = Session.create(...)  # created via Session.create or Session.continue_
cli = await KimiCLI.create(session)
```

Documented parameters of `KimiCLI.create` include `config`, `model_name`, `thinking`, `yolo`, `afk`, `runtime_afk`, `plan_mode`, `resumed`, `ui_mode`, `agent_file`, `mcp_configs`, `skills_dirs`, `max_steps_per_turn`, `max_retries_per_step`, `max_ralph_iterations`, `startup_progress`, and `defer_mcp_loading`.

`KimiCLI` exposes properties:

- `soul` → `KimiSoul`
- `session` → `Session`

### Configuration

- User config: `~/.kimi/config.toml`
- Logs, sessions, and MCP config live in `~/.kimi/`
- Logs are written to `<share dir>/logs/kimi.log`

### Web UI / Visualizer (development)

From the `Makefile`:

```bash
make web-back    # uvicorn kimi_cli.web.app:create_app --factory --reload --port 5494
make web-front   # npm --prefix web run dev

make vis-back    # uvicorn kimi_cli.vis.app:create_app --factory --reload --port 5495
make vis-front   # npm --prefix vis run dev
```

The web UI defaults to port `5494`; the tracing visualizer defaults to port `5495` (both defined as `DEFAULT_PORT` in their respective `app.py` files).

### Build & test commands

From `AGENTS.md` and the `Makefile`:

```bash
make prepare      # sync deps + install git hooks
make format       # auto-format all workspace packages
make check        # lint + type checks for all packages
make test         # run all test suites
make ai-test      # run the AI test suite
make build        # build Python packages for release
make build-bin    # build one-file PyInstaller binary
```

Direct tool usage should go through `uv run ...`.

---

## Main Features

Features explicitly evidenced in the provided source:

- **Interactive shell UI** (`src/kimi_cli/ui/shell/`) — default interactive experience with TUI input, shell command mode, and slash command autocomplete.
- **ACP server mode** for IDE integrations (`src/kimi_cli/acp/`).
- **MCP tool loading** via `fastmcp` (`src/kimi_cli/mcp.py`, tools stored in the share dir).
- **Built-in tools** under `src/kimi_cli/tools/`: `agent`, `shell`, `file`, `web`, `todo`, `background`, `dmail`, `think`, `plan`.
- **Subagents** — builtin subagent types registered via `LaborMarket`; instances persisted under `session/subagents/<agent_id>/` and resumable by `agent_id`.
- **Agent specs** as YAML under `src/kimi_cli/agents/`, loaded by `src/kimi_cli/agentspec.py`; specs can `extend` base agents and select tools by import path.
- **Approvals** — `ApprovalRuntime` is the session-level source of truth for pending approvals; approvals are projected onto the wire stream.
- **Wire protocol** — event types and transport between soul and UI (`src/kimi_cli/wire/`), with UI frontends shell/print/acp/wire.
- **Slash commands and skills** — standard skills register `/skill:<skill-name>` (loads `SKILL.md` as user prompt); flow skills register `/flow:<skill-name>`.
- **Compaction** of conversation context (`src/kimi_cli/soul/compaction.py`).
- **Web UI** (Technical Preview) with auth middleware, CORS, GZip, and static asset caching (`src/kimi_cli/web/app.py`).
- **Agent Tracing Visualizer** (Technical Preview) with sessions/statistics/system routers (`src/kimi_cli/vis/app.py`).
- **OAuth / auth** support (`src/kimi_cli/auth/`, `src/kimi_cli/auth/oauth.py`).
- **Telemetry** (can be disabled via config or `KIMI_DISABLE_TELEMETRY`).
- **Hooks** engine (`src/kimi_cli/hooks/`).
- **Notifications** and **background tasks** (`src/kimi_cli/notifications/`, `src/kimi_cli/background/`).
- **Standalone binaries** via PyInstaller, one-file and one-dir modes (`kimi.spec`).

---

## Architecture

Based on `AGENTS.md` and the folder structure:

- **CLI entry**: `src/kimi_cli/cli/__init__.py` (Typer) parses flags and routes into `KimiCLI` in `src/kimi_cli/app.py`.
- **App/runtime setup**: `KimiCLI.create` loads config (`config.py`), chooses model/provider (`llm.py`), builds a `Runtime` (`soul/agent.py`), loads an agent spec, restores `Context`, then constructs `KimiSoul`.
- **Agent specs**: YAML under `src/kimi_cli/agents/`, loaded by `agentspec.py`. Builtin prompt args include `KIMI_NOW`, `KIMI_WORK_DIR`, `KIMI_WORK_DIR_LS`, `KIMI_AGENTS_MD`, `KIMI_SKILLS`, `KIMI_OS`, `KIMI_SHELL`.
- **Tooling**: `soul/toolset.py` loads tools by import path and runs tool calls; MCP tools loaded via `fastmcp`.
- **Subagents**: `LaborMarket` in `soul/agent.py`; `Agent` tool creates/resumes instances; `SubagentStore` persists metadata.
- **Core loop**: `soul/kimisoul.py` — accepts user input, handles slash commands, appends to `Context`, calls the LLM (kosong), runs tools, performs compaction.
- **Approvals**: `soul/approval.py` is the tool-facing facade; `approval_runtime/` holds session-level state.
- **UI/Wire**: `soul/run_soul` connects `KimiSoul` to a `Wire`; UIs live in `src/kimi_cli/ui/` (shell/print/acp/wire).
- **Slash commands**: soul-level in `soul/slash.py`, shell-level in `ui/shell/slash.py`.

### Repository layout

```
.agents/skills/     # agent skill definitions (codex-worker, gen-changelog, gen-docs, release, ...)
klips/              # Kimi Code CLI Improvement Proposals
packages/kaos/      # PyKAOS workspace package
packages/kimi-code/ # kimi-code workspace package
packages/kosong/    # kosong workspace package
scripts/            # build, install, and maintenance scripts
sdks/kimi-sdk/      # kimi-sdk workspace package
src/kimi_cli/       # main package source
tests_ai/           # AI test suite
tests_e2e/          # end-to-end tests (wire protocol, MCP CLI, etc.)
vis/                # tracing visualizer frontend (Vite/React)
web/                # web UI frontend (Vite/React)
```

---

## Package Metadata

### `kimi-cli` (root)

| Field | Value |
|---|---|
| Name | `kimi-cli` |
| Version | `1.52.0` |
| Requires-Python | `>=3.12` |
| Build backend | `uv_build` (`uv_build>=0.8.5,<0.10.0`) |
| Module name | `kimi_cli` |
| Classifier | `Development Status :: 7 - Inactive` |

**Runtime dependencies** (from `pyproject.toml`):

`agent-client-protocol==0.8.0`, `aiofiles>=24.0,<26.0`, `aiohttp==3.13.3`, `typer==0.21.1`, `kosong[contrib]==0.56.0`, `loguru>=0.6.0,<0.8`, `prompt-toolkit==3.0.52`, `pillow==12.2.0`, `pyyaml==6.0.3`, `rich==14.2.0`, `ripgrepy==2.2.0`, `streamingjson==0.0.5`, `trafilatura==2.0.0`, `lxml==6.0.2`, `tenacity==9.1.2`, `fastmcp==3.2.4`, `pydantic==2.12.5`, `httpx[socks]==0.28.1`, `pykaos==0.9.0`, `batrachian-toad==0.5.23; python_version >= "3.14"`, `tomlkit==0.14.0`, `jinja2==3.1.6`, `pyobjc-framework-cocoa>=12.1 ; sys_platform == 'darwin'`, `fastapi>=0.115.0`, `uvicorn[standard]>=0.32.0`, `scalar-fastapi>=1.5.0`, `websockets>=14.0`, `keyring>=25.7.0`, `setproctitle>=1.3.0`.

**Development dependencies** (`[dependency-groups] dev`):

`pyinstaller==6.18.0`, `inline-snapshot[black]>=0.31.1`, `pyright>=1.1.407`, `ty>=0.0.9`, `pytest>=9.0.2`, `pytest-asyncio>=1.3.0`, `ruff>=0.14.10`.

### Workspace packages

| Package | Path | Version | Description |
|---|---|---|---|
| `kosong` | `packages/kosong` | `0.56.0` | "The LLM abstraction layer for modern AI agent applications." |
| `pykaos` | `packages/kaos` | `0.9.0` | (description empty in metadata) |
| `kimi-code` | `packages/kimi-code` | `1.52.0` | "[Archived] Legacy PyPI package, NOT the new Kimi Code CLI." |
| `kimi-sdk` | `sdks/kimi-sdk` | `0.2.1` | "A lightweight Python SDK for the Kimi API." |

**kosong dependencies:** `anthropic>=0.78.0`, `google-genai>=1.56.0`, `jsonschema>=4.25.1`, `loguru>=0.6.0,<0.8`, `openai>=2.14.0,<2.15.0`, `pydantic>=2.12.5`, `python-dotenv>=1.2.1`, `typing-extensions>=4.15.0`, `mcp>=1,<2`. Optional extra `contrib`: `anthropic>=0.78.0`, `google-genai>=1.55.0`.

**pykaos dependencies:** `aiofiles>=24.0,<26.0`, `asyncssh==2.21.1`. Per `AGENTS.md`, PyKAOS is "a lightweight Python library providing an abstraction layer for agents to interact with operating systems. File operations and command executions via KAOS can be easily switched between local environment and remote systems over SSH."

**kimi-sdk dependencies:** `kosong>=0.37.0`.

**kimi-code dependencies:** none declared.

### Project URLs (from `pyproject.toml`)

| Label | URL |
|---|---|
| Kimi Code CLI | <https://github.com/MoonshotAI/kimi-code> |
| Migration Guide | <https://moonshotai.github.io/kimi-code/en/guides/migration> |
| Source | <https://github.com/MoonshotAI/kimi-cli> |

---

## Contributing

Guidance from `AGENTS.md`:

- Use `uv` and `uv run ...` for tools.
- Conventional Commits format: `<type>(<scope>): <subject>`; allowed types: `feat`, `fix`, `test`, `refactor`, `chore`, `style`, `docs`, `perf`, `build`, `ci`, `revert`.
- **Versioning is minor-bump-only** (`MAJOR.MINOR.PATCH`): patch is always `0`; minor is bumped for any change; major only by explicit manual decision. Applies to all packages in the repo (root, `packages/*`, `sdks/*`).
- Run `make format`, `make check`, and `make test` before submitting changes.
- Tests use pytest + pytest-asyncio; test files follow `tests/test_*.py`.
- Ruff handles lint + format (rules: `E`, `F`, `UP`, `B`, `SIM`, `I`); pyright + ty for type checks; line length 100.

**Release workflow (summary from `AGENTS.md`; full procedure in `.agents/skills/release/SKILL.md`):**

1. Ensure `main` is up to date.
2. Create a release branch, e.g. `bump-0.68` or `bump-pykaos-0.5.3`.
3. Update `CHANGELOG.md`: add a new `## 0.68 (YYYY-MM-DD)` section below `## Unreleased`.
4. Update `pyproject.toml` version.
5. Run `uv sync` to align `uv.lock`.
6. Commit the branch and open a PR.
7. Merge the PR, then switch back to `main` and pull latest.
8. Tag and push (`git tag 0.68` or `git tag pykaos-0.5.3`; `git push --tags`).
9. GitHub Actions handles the release after tags are pushed.

Additional contributor files referenced in the repo: `CONTRIBUTING.md` (contents not included in provided source).

---

## License

Licensed under the **Apache License, Version 2.0** (see `LICENSE`).

`NOTICE` states:

> Kimi Code CLI — Copyright 2025 Moonshot AI
>
> This product includes software developed at Moonshot AI (<https://www.moonshot.ai/>).
>
> The Kimi Code CLI project (formerly Kimi CLI) contains or reuses code that is licensed under the Apache 2.0 license from the following projects:
> - OpenAI Codex (<https://github.com/openai/codex>) — see `src/kimi_cli/skills/skill-creator/SKILL.md`
>
> OpenAI Codex — Copyright 2025 OpenAI

---

## Contact / Author

- Copyright holder: **Moonshot AI** (from `NOTICE`)
- Security contact: **code@moonshot.ai** (use `[security]` in the subject, per `SECURITY.md`)
- For Kimi Code CLI security issues, follow its [security policy](https://github.com/MoonshotAI/kimi-code/security/policy)

---

## Badges

Badges cannot be determined from the provided source materials. Omitted.

---

## Additional Notes

- The Nix flake sets `KIMI_CLI_NO_AUTO_UPDATE "1"` in the wrapped `kimi` binary.
- Web UI security-related environment variables (from `src/kimi_cli/web/app.py`): `KIMI_WEB_SESSION_TOKEN`, `KIMI_WEB_ALLOWED_ORIGINS`, `KIMI_WEB_ENFORCE_ORIGIN`, `KIMI_WEB_RESTRICT_SENSITIVE_APIS`, `KIMI_WEB_MAX_PUBLIC_PATH_DEPTH`, `KIMI_WEB_LAN_ONLY`.
- Visualizer restriction flag: `KIMI_VIS_RESTRICT_OPEN_IN` (from `src/kimi_cli/vis/app.py`).
- Telemetry can be disabled with `KIMI_DISABLE_TELEMETRY` or via config (`config.telemetry`).
- The exact behavior of `scripts/install.sh`, `scripts/install.ps1`, `CONTRIBUTING.md`, and `SECURITY.md` beyond the excerpts provided cannot be fully determined from the given source.