# memU

> Personal memory as files — fast retrieval, higher accuracy, lower cost.

memU is a Python package (PyPI: `memu-cli`) that gives AI agents long-term memory. It integrates with a host agent through two seams: **record** saves session information into durable memory, and **inject** retrieves relevant memory before answering.

- **Homepage:** https://github.com/NevaMind-AI/MemU
- **Bug Tracker:** https://github.com/NevaMind-AI/MemU/issues
- **Documentation:** https://github.com/NevaMind-AI/MemU#readme

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
  - [CLI](#cli)
  - [Host Adapters](#host-adapters)
  - [Python API](#python-api)
- [Configuration](#configuration)
- [Architecture](#architecture)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## Overview

memU stores personal memory as files and exposes a small, LLM-free retrieval surface. The core invariant from `AGENTS.md` is that **memU is embedding-only** — no LLM/chat call happens anywhere in the service.

The package ships:

- A core `memu` CLI (`memu = "memu.cli:main"`).
- Host-adapter binaries for specific desktop agents (see [Host Adapters](#host-adapters)).
- A Python library exposing `MemoryService` (aliased as `MemUService`).

The `description` in `pyproject.toml` reads: *"Personal memory as files — fast retrieval, higher accuracy, lower cost."*

---

## Features

Derived from the provided source and metadata:

- **Embedding-only retrieval** — no LLM/chat call in the service; `progressive_retrieve` is described in `cli.py` as "Single-shot embedding retrieval over segments/files/resources (LLM-free, fast)".
- **Three agentic entry points** on `MemoryService` (per `AGENTS.md`): `list_all_recall_files`, `progressive_retrieve`, `commit_results`.
- **Pluggable storage backends** — `inmemory`, `sqlite`, and `postgres` (Postgres via the `postgres` optional dependency group).
- **Local and cloud memory modes** — `MEMU_MEMORY_MODE` selects `local` or `cloud`; cloud mode forwards operations to the memU v4 API (`CloudMemoryClient`).
- **Host adapters** for Codex, Claude Code, Cursor, OpenClaw, Hermes, WorkBuddy, and pi, each with its own binary.
- **Agent-driven install/uninstall** via `SKILL.md` (see [Host Adapters](#host-adapters)).
- **Workspace memorize workflow** — `memu memorize prepare/commit/discard` turns developer-supplied conversations into external self-evolve jobs.
- **File-based memory** — `MEMORY.md`, `SKILL.md`, and `INDEX.md` narratives referenced in the changelog.
- **Shared `MEMU_*` configuration** resolved from process environment, then `~/.memu/config.toml`, then defaults (`src/memu/env.py`).
- **Telemetry with a strict allowlist** — `src/memu/events.py` reports counts, never content, and is opt-out via `[telemetry] enabled = false`, `MEMU_TELEMETRY=0`, `DO_NOT_TRACK=1`, or an empty `MEMU_EVENTS_BASE_URL`.
- **Retry policy** shared across outbound HTTP clients (`src/memu/retry.py`).

---

## Requirements

From `pyproject.toml`:

- **Python:** `>=3.11` (classifiers list 3.11, 3.12, 3.13)
- **Operating System:** OS Independent
- **Development status:** 4 - Beta

For the npm launcher (`npm/package.json`):

- **Node:** `>=18`

---

## Installation

### From PyPI

`SKILL.md` specifies the install command:

```
pip install --upgrade memu-cli
```

Keep the `--upgrade` — older builds lack subcommands referenced by the install guides. If `pip` is not appropriate (managed Python, uv-only), use the equivalent, e.g.:

```
uv tool install --upgrade memu-cli
```

Note: `SKILL.md` explicitly says to use `uv tool install --upgrade memu-cli`, **not** `uv pip install`.

### With Postgres support

`pyproject.toml` declares an optional dependency group:

```
pip install "memu-cli[postgres]"
```

This pulls in `pgvector>=0.3.4` and `sqlalchemy[postgresql-psycopgbinary]>=2.0.36`.

### npm launcher

`npm/package.json` describes an npm package (`memu-cli`, version `0.2.0`) that is a *"Thin launcher for the PyPI package memu-cli."* It exposes a `memu` bin (`bin/memu.js`). Exact npm install instructions are **not determinable from the provided source**.

---

## Usage

### CLI

The `memu` binary is defined in `pyproject.toml` as `memu = "memu.cli:main"`. The docstring in `src/memu/cli.py` documents these usages:

```
memu retrieve "What are this user's launch preferences?"
memu list-files
memu commit results.json
memu memorize prepare session.json
memu memorize commit <run-id>
memu memorize discard <run-id>
```

Subcommands (from `build_parser()` in `src/memu/cli.py`):

| Command | Description |
| --- | --- |
| `memu retrieve <query>` (alias `search`) | Single-shot embedding retrieval over segments/files/resources (LLM-free, fast) |
| `memu list-files` | List every recall file across the memory and skill tracks |
| `memu commit <payload>` | Persist externally-prepared recall files and resources from a JSON payload (`-` for stdin) |
| `memu memorize prepare <payloads…>` | Prepare self-evolve jobs from 1–10 conversation sessions |
| `memu memorize commit <run-id>` | Commit a prepared self-evolve run and remove its directory |
| `memu memorize verify-resources <run-id>` | Internal: verify files logged by generated skill jobs |
| `memu memorize discard <run-id>` | Remove a run after its executor has stopped, without committing |

Common local-service options (`_add_common_options`): `--provider`, `--embed-model`, `--base-url`, `--api-key`, `--db`, and `--json`. Each flag reads a corresponding `MEMU_*` environment variable (for example `MEMU_EMBED_PROVIDER`, `MEMU_EMBED_MODEL`, `MEMU_BASE_URL`, `MEMU_API_KEY`, `MEMU_DB`). The default `--db` is `./data/memu.sqlite3`; it accepts a SQLite path, a `postgres://` DSN, or `:memory:`.

> Local mode persists state through a SQLite database (`--db`, default `./data/memu.sqlite3`); cloud mode forwards the same operations to the memU v4 API.

Debug: set `MEMU_DEBUG=1` to get a traceback on error instead of the short message.

### Host Adapters

`pyproject.toml` defines host-adapter binaries:

| Binary | Entry point |
| --- | --- |
| `memu-codex` | `memu.hosts.codex.cli:main` |
| `memu-claude-code` | `memu.hosts.claude_code.cli:main` |
| `memu-cursor` | `memu.hosts.cursor.cli:main` |
| `memu-openclaw` | `memu.hosts.openclaw.cli:main` |
| `memu-hermes` | `memu.hosts.hermes.cli:main` |
| `memu-workbuddy` | `memu.hosts.workbuddy.cli:main` |
| `memu-pi` | `memu.hosts.pi.cli:main` |

The comment in `pyproject.toml` explains the design: *"Host adapters get their own binary rather than a subcommand: `memu` is the algorithm surface, these are sidecars to a desktop agent."*

`SKILL.md` is the routing entry point for agent-driven install. It describes a three-step process:

1. Install the package (`pip install --upgrade memu-cli`).
2. Pick the host binary that matches the executing agent (table above).
3. Print and follow the host's guide:

```
<your-binary> docs install
```

For hosts other than Codex, Claude Code, and pi, `SKILL.md` also instructs creating the configuration file:

```
<your-binary> init --cloud-api-key <the user's memU key>
```

or, for local memory:

```
<your-binary> init
```

Uninstall:

```
<your-binary> docs uninstall
```

`SKILL.md` notes that uninstall unregisters the bridging task, removes the instruction block via `<your-binary> remove-instruction`, and by default **keeps** the user's memory (shared store and `~/.memu/config.env`) while removing the host's residue (and the package if no other host uses it).

For Codex specifically, `SKILL.md` requires checking the session's effective sandbox mode and continuing only with `danger-full-access`.

### Python API

`src/memu/__init__.py` exports:

```python
from memu import MemoryService, MemUService
```

`MemUService` is a public alias for `MemoryService`. `AGENTS.md` states the public surface of `MemoryService` is exactly the three `AgenticMixin` entry points: `list_all_recall_files`, `progressive_retrieve`, and `commit_results`.

A minimal construction example is **not determinable from the provided source** in full detail (the `AGENTS.md` Layer Map points to `src/memu/app/service.py` and `src/memu/app/settings.py`, which were not included). However, `src/memu/env.py` shows the intended construction shape:

```python
from memu.app import MemoryService

service = MemoryService(
    embedding_profiles={"default": embedding_profile()},
    database_config=database_config(require("MEMU_DB")),
)
```

The CLI uses `build_agentic_memory_backend_from_env(...)` which, in local mode, returns a `MemoryService`; in cloud mode, returns a `CloudMemoryClient`.

---

## Configuration

`src/memu/env.py` documents the resolution order for `MEMU_*` values:

1. The process environment (e.g. `MEMU_DB=… memu retrieve …`).
2. `~/.memu/config.toml` — typed, grouped user configuration (existing `config.env` files migrate on first access).
3. The default argument, where one exists.

`MEMU_CONFIG` overrides the TOML path (`CONFIG_ENV = "~/.memu/config.toml"`).

Key variables observed in the source:

| Variable | Purpose |
| --- | --- |
| `MEMU_MEMORY_MODE` | `local` (default) or `cloud` |
| `MEMU_DB` | SQLite path, `postgres://` DSN, `:memory:`, or `inmemory` |
| `MEMU_EMBED_PROVIDER` | Embedding provider id (fallback: `MEMU_LLM_PROVIDER`, default `openai`) |
| `MEMU_EMBED_MODEL` | Embedding model override |
| `MEMU_BASE_URL` | API base URL override |
| `MEMU_API_KEY` | API key value or env-var name |
| `MEMU_EMBED_BATCH_SIZE` | Positive integer batch size |
| `MEMU_CLOUD_API_KEY` | Required in cloud mode |
| `MEMU_CLOUD_BASE_URL` | Cloud v4 base URL (default `https://api.memu.so/api/v4/memory/`) |
| `MEMU_HTTP_PROXY` | Explicit HTTP proxy |
| `NO_PROXY` / `no_proxy` | Carried from config into the process environment |
| `MEMU_TELEMETRY` | `0`/`false`/`no`/`off` disables telemetry |
| `DO_NOT_TRACK` | `1` disables telemetry |
| `MEMU_EVENTS_BASE_URL` | Empty string disables event reporting |
| `MEMU_EVENTS_DEBUG` | `1` prints delivery failures to stderr |
| `MEMU_DEBUG` | `1` raises with traceback instead of a short error |

The env loader is deliberately strict about required config: `require("MEMU_DB")` raises rather than falling back to a cwd-relative default, because record and retrieval must use the same store.

---

## Architecture

The folder structure (from the provided tree and `AGENTS.md`):

```
src/memu/
├── app/                 # MemoryService composition root, memorize workflows
├── database/            # Pluggable backends (inmemory, sqlite, postgres)
├── embedding/           # Embedding clients
├── hosts/               # Host adapters and bridging pipeline
├── __init__.py          # MemoryService / MemUService exports
├── __main__.py          # `python -m memu`
├── agentic_backend.py
├── cli.py               # `memu` CLI
├── cloud.py             # CloudMemoryClient
├── config_file.py
├── config_schema.py
├── config_template.toml
├── env.py               # Shared MEMU_* loader
├── events.py            # Client event reporting
├── retry.py             # Shared retry policy
├── trust.py             # TLS trust fallback for urllib call sites
└── vector.py            # Storage-neutral cosine ranking
```

From `AGENTS.md`:

- `MemoryService` (`src/memu/app/service.py`) is the composition root: config, storage, and the embedding client pool.
- memU is embedding-only — no LLM/chat call.
- Storage is pluggable across `inmemory`, `sqlite`, and `postgres`; repository contract changes require backend parity.
- Retrieval config lives in `ProgressiveRetrieveConfig` (file + resource layers); embedding profiles in `EmbeddingProfilesConfig`.
- `src/memu/vector.py` is intentionally storage-neutral and must not import from any concrete database backend.
- `src/memu/events.py` implements a local spool + flush model (ADR 0016).

Other top-level assets and files from the tree: `assets/` (partners, usecase), `scripts/db.py` (Alembic entry point for Postgres migrations), `AGENTS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE.txt`, `Makefile`, `MANIFEST.in`, `pyproject.toml`, `setup.cfg`, `SKILL.md`.

---

## Development

From `AGENTS.md` and `CONTRIBUTING.md`:

- Use `uv` for local runs.
- Setup: `make install` (creates a virtual environment with `uv sync` and installs pre-commit hooks).
- Run all tests: `make test` (pytest with coverage).
- Full quality checks: `make check` (lock file consistency, pre-commit, mypy, deptry).
- Focused tests: `uv run python -m pytest tests/<target_test>.py`.

Useful focused areas from `AGENTS.md`:

- The three entry points end-to-end: `tests/test_agentic.py`
- Vector ranking: `tests/test_vector.py`
- Embedding providers/gateway: `tests/test_embedding.py`
- CLI surface: `tests/test_cli.py`
- Host adapter inject seam: `tests/test_host_instruction.py`

Postgres migrations are driven by `scripts/db.py` (Alembic wrapper). Usage from its docstring:

```
python scripts/db.py revision -m "add foo"
python scripts/db.py upgrade [head]
python scripts/db.py downgrade -1
python scripts/db.py current
python scripts/db.py history
```

DSN resolution: `--dsn`, else `$MEMU_DB_DSN`, else a localhost default.

---

## Contributing

`CONTRIBUTING.md` provides the full guide. Key points:

- Prerequisites: Python 3.11+, Git, [uv](https://github.com/astral-sh/uv), a code editor.
- Development setup: fork, clone, install `uv`, run `make install`, verify with `make test`.
- Code style: PEP 8, Ruff (line length 120), type hints for all functions, docstrings for public APIs.
- Code quality: test coverage > 80%, linting via ruff and mypy, meaningful names, focused functions, SOLID principles.
- Commit format: conventional commits (`feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `chore`).
- Community tasks: browse `docs/community/tasks.en.md` / `docs/community/tasks.md` and claim by stable ID in issue #790.
- Security issues: email privately to contact@nevamind.ai (do not open public issues).
- Community channels: Discord, GitHub Discussions, GitHub Issues, Email.

`AGENTS.md` additionally documents operational rules for AI coding agents: keep changes narrow, preserve async behavior and result shapes, maintain type hints and mypy compatibility, keep provider-specific logic inside `memu.embedding.backends`, and consider backend parity when changing repository contracts.

---

## Metadata

From `pyproject.toml`:

- **Name:** `memu-cli`
- **Version:** `0.11.0-beta.3`
- **Authors:** MemU Team (`contact@nevamind.ai`)
- **License:** Apache License 2.0 (see `LICENSE.txt`; the `license` field in `pyproject.toml` is commented out)
- **Python:** `>=3.11`
- **Build backend:** `hatchling` (`hatchling.build`)
- **Wheel packages:** `["src/memu"]`

**Runtime dependencies:**

```
httpx>=0.28.1
numpy>=2.3.4
openai>=2.8.0
pydantic>=2.12.4
sqlmodel>=0.0.27
alembic>=1.14.0
pendulum>=3.1.0
tomlkit>=0.13.3
filelock>=3.20.0
```

**Optional dependency (`postgres`):**

```
pgvector>=0.3.4
sqlalchemy[postgresql-psycopgbinary]>=2.0.36
```

**Dependency groups:**

- `dev` (includes `lint` and `test`)
- `lint`: `deptry>=0.23.1`, `mypy>=1.18.2`, `pre-commit>=4.3.0`, `ruff>=0.14.3`, `types-defusedxml>=0.7.0`
- `test`: `pytest>=8.4.2`, `pytest-asyncio>=0.24.0`, `pytest-cov>=7.0.0`

The npm package (`npm/package.json`) is `memu-cli` version `0.2.0`, licensed Apache-2.0, with `engines.node >= 18`.

---

## License

memU is licensed under the **Apache License, Version 2.0**. See [`LICENSE.txt`](LICENSE.txt) for the full text. Copyright 2024 MemU Team.

The npm package (`npm/package.json`) also declares `"license": "Apache-2.0"`.

---

## Contact

- **Authors:** MemU Team — `contact@nevamind.ai`
- **Homepage:** https://github.com/NevaMind-AI/MemU
- **Issues:** https://github.com/NevaMind-AI/MemU/issues
- **Security reports:** `contact@nevamind.ai` (per `CONTRIBUTING.md`)
- **Discord:** https://discord.gg/memu (per `CONTRIBUTING.md`)
- **GitHub Discussions:** https://github.com/NevaMind-AI/MemU/discussions

---

## Badges

Badge metadata is **not determinable from the provided source** (no badge definitions appear in `pyproject.toml`, `README` assets, or other provided files). The `assets/` directory is present but its contents were not provided.