# Caveman

**Durable, recoverable context compression for coding agents — with truthful, inferred metering.**

Caveman wraps coding agents (Claude Code, Codex, Gemini, OpenCode, Pi, Aider, Qwen, Hermes, Kilo, OpenClaw) to compress context and tool output while keeping every original recoverable byte-for-byte through a content-addressable recovery (CCR) store. It ships as a CLI, a set of Go binaries, an HTTP proxy, MCP servers, SDKs, and native harness extensions.

> All savings and token figures reported by Caveman are **`inferred`** (local estimates) until explicitly verified. Caveman never claims verified savings it cannot prove.

---

## Table of Contents

- [Description](#description)
- [Main Features](#main-features)
- [Installation](#installation)
- [Usage](#usage)
- [Requirements](#requirements)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Development](#development)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)
- [Authors & Contact](#authors--contact)
- [Package Metadata](#package-metadata)
- [Badges](#badges)

---

## Description

Caveman is a context-compression layer for AI coding agents. Its goal is to reduce the tokens an agent sends and receives — saving cost and latency — **without ever losing information**, because every compressed payload is stored in a durable recovery store and can be restored exactly (or partially, by BM25 query) via a recovery handle.

Compression and metering run in companion **Go binaries**; the CLI is a thin TypeScript/Node wrapper that shells out to them. Local savings stay `inferred` until verified.

Key design principles visible throughout the source:

- **Byte-safe / fail-open**: on any internal problem, the original bytes are forwarded unchanged rather than failing the request.
- **Compression must never outrun recovery**: shrinking is only performed when the recovery path (MCP `caveman_retrieve`) is actually reachable and callable by the session.
- **Truthful metering**: every result carries a `basis` (`inferred`) and a `token_count_basis`; nothing is fabricated.
- **Deterministic, recoverable handles**: `ccr://` / `ccr_` handles resolve across processes via a shared on-disk store.

---

## Main Features

- **Recoverable compression** of prompts, tool catalogs, tool output, and JSON (via TOON) with byte-exact recovery.
- **Native harness integration** for Claude Code, Codex, Gemini, OpenCode, Pi, Aider, Qwen, Hermes, Kilo, and OpenClaw — routing agents through a local proxy with lifecycle hooks.
- **Local byte-safe HTTP proxy** (`caveman-proxy`) with zero cloud dependencies; optional managed gateway.
- **MCP servers**:
  - `caveman-mcp` — recovery tools over stdio (shared CCR store).
  - `caveman-browse` — browser automation via CDP with compressed snapshots.
  - `cavemem` — durable agent memory (`remember`/`recall`/`supersede`/`history`/`forget`/`recover`).
  - **Code-Mode** gateway that indexes downstream MCP servers and built-in repo/pr/browse upstreams into a sandboxed pipeline/QuickJS runtime.
- **Durable memory** (`cavemem`) with BM25 recall, token-budget packing, supersession history, and consent-gated forgetting.
- **Browser driver** (`caveman-browse`) using headless Chrome over CDP, with target/UID snapshots and recovery handles.
- **Tool catalog shrinking** (`caveman-shrink`) for MCP/OpenAI tool schemas, with `lint` and `recover`.
- **TOON** compact JSON representation (`toon encode|decode`) — stateless JSON⇄TOON conversion.
- **Pixel mode** (`pixel render|simulate`) — render text to PNG pages with tunable density.
- **SDKs**: zero-dependency TypeScript (`@caveman-ai/sdk`) and stdlib-only Python (`caveman-sdk`) clients for tracing, tool deferral, checkpoints, and recoverable compression.
- **Device authorization flow** (`@caveman-ai/device-auth`) — RFC 8628 device login with slow-down pacing and delivery acknowledgement.
- **Subagent-tax** measurement tool — locally capture how large a prefix each harness sends per call, no provider API calls.
- **Native Pi extension** with `caveman_retrieve` tool, byte-stable Core injection, gated provider routing, and tool-output shrinking.
- **Skills** (`caveman-learn`, `caveman-explore`) — consent-gated learn/apply loop and read-only FastContext exploration.
- **Docker & Compose** deployment (`deploy/docker-compose.yml`), Postgres middleware store profile, and distroless image.
- **WASM engine** (`caveman-wasm`) exposing `cavemanCompress`, `cavemanDetect`, `cavemanRetrieve` to browsers.
- **Evals** (`caveman-engine evals run`) with embedded or caller-supplied fixtures.
- **Strict fail-closed behavior** on configuration, identity, and TLS errors; secrets never echoed to logs.

---

## Installation

### CLI (Node)

The primary user-facing entry point is the npm CLI package `@caveman-ai/cli` (binaries `caveman` and `cave`):

```console
npm install -g @caveman-ai/cli
# or
npx @caveman-ai/cli setup
```

The CLI requires Node `>=22.13`. Companion Go binaries are installed and verified by `caveman setup` (signed release binaries are fetched; see `BINARY_RELEASE` / `BINARY_SIGNING_PUBKEY` in the generated module).

### Go binaries (build from source)

Each companion binary is a standalone Go `main` package. Build with the module's Go toolchain (see `go.mod`), e.g.:

```console
go build ./proxy/cmd/caveman-proxy
go build ./engine/cmd/caveman-engine
go build ./mcp/cmd/caveman-mcp
go build ./mcp/cmd/cavemem
go build ./browse/cmd/caveman-browse
go build ./shrink/cmd/caveman-shrink
```

Build the WASM engine:

```console
GOOS=js GOARCH=wasm go build ./engine/cmd/caveman-wasm
```

### Docker

```console
docker build -t caveman .
docker run --rm -v "$PWD:/src" caveman --check /src
```

### Docker Compose (proxy + optional Postgres)

Configuration goes in `deploy/.env`. A token is required; generate one with `openssl rand -hex 32`:

```console
cd deploy
cp .env.example .env   # then set CAVEMAN_AUTH_TOKEN
docker compose up -d
# with Postgres middleware store:
docker compose --profile postgres up -d
```

The image is distroless; probe readiness from the host with `GET http://localhost:8787/health/ready`.

### SDKs

TypeScript (`@caveman-ai/sdk`, Node `>=22.12`):

```console
npm install @caveman-ai/sdk
```

Python (`caveman-sdk`, `requires-python >= 3.11`, no runtime deps):

```console
pip install caveman-sdk
```

### Pi extension

```console
npm install @caveman-ai/pi
```

---

## Usage

### CLI

```console
caveman setup                 # inspect install state and wire agents
caveman wrap claude           # launch an agent through the proxy
caveman start                 # run the local proxy
caveman doctor <agent> --fix  # diagnose and repair wiring
```

Representative subcommand groups (from the CLI's discovery map):

- **think**: `compress`, `shrink`, `shrink-hook`, `toon`, `convert`
- **remember**: `mem`, `retrieve`
- **execute**: `mcp`, `hooks`, `browse`, `skills`, `practices`, `sdk`
- **inspect**: `stats` (see `stats-cli`), `status`, `doctor`, and more

Example:

```console
caveman wrap codex
caveman stats --recent 20
```

### Engine binary

```console
caveman-engine compress < input.txt > output.txt      # JSON report on stderr
caveman-engine detect < input.txt
caveman-engine retrieve <ccr_handle> [query]
caveman-engine stats
caveman-engine registry
caveman-engine toon encode|decode
caveman-engine pixel render [--cols N] [--multicol N] [--density conservative|balanced|max] [--dense] [--no-reflow] <file>
caveman-engine pixel simulate [--model MODEL] [--density ...] <request.json>
caveman-engine evals run [--fixtures DIR]
caveman-engine version [--json]
```

The `compress` path is fail-open: on CCR failure it forwards the original bytes and still emits an accounted report. A panic in the engine is converted to exit code `3` with an actionable message (distinct from `1` operational failure and `2` usage error).

### MCP server

```console
caveman-mcp                    # stdio MCP; shared CCR store (~/.caveman/ccr.db)
CAVEMAN_MCP_EPHEMERAL=1 caveman-mcp   # in-memory store, no disk
caveman-mcp codemode [--discover] [--trust-workspace] [--no-js] ...
caveman-mcp tools [--no-browse] [--no-retrieve]
caveman-mcp version --json
```

### Code-Mode

```console
caveman-mcp codemode --discover --workspace .
```

Indexes downstream MCP servers plus built-in `repo`, `pr`, and optional `browse` upstreams into the sandboxed `codemode_execute` / `codemode_mutate` tools.

### Browser

```console
CAVEMAN_BROWSE_HEADFUL=1 caveman-browse     # MCP server
caveman-browse snapshot <url> [query]
caveman-browse act <uid> <action> [text]
caveman-browse eval <expression>
caveman-browse recover <handle> [query]
caveman-browse close
```

Chrome is auto-launched on `127.0.0.1:9333` (override with `CAVEMAN_BROWSE_CDP`, `CAVEMAN_BROWSE_PORT`, `CAVEMAN_BROWSE_CHROME`).

### Durable memory

```console
cavemem remember "the deploy key is rotated monthly" | cavemem remember --stdin
cavemem recall "deploy key rotation" [limit] [token_budget]
cavemem supersede <id> --stdin
cavemem history <id>
cavemem forget <id>
cavemem recover <handle>
cavemem version --json
```

MCP tools: `cavemem_remember`, `cavemem_recall`, `cavemem_supersede`, `cavemem_history`, `cavemem_forget`. Recall is BM25-ranked behind a conservative threshold; hits are packed within a token budget (default 2000, explicit `0` = unlimited).

### Tool catalog shrinking

```console
caveman-shrink < catalog.json > shrunk.json
caveman-shrink lint catalog.json
caveman-shrink recover <handle>
caveman-shrink version --json
```

### Proxy

```console
caveman-proxy serve
caveman-proxy stats [--recent N]
caveman-proxy status
caveman-proxy trial analyze|report|export
caveman-proxy usage import|link|refresh|unlink
caveman-proxy learn scan [--repo substring] --retro [--behavior-budget-ms N] [--retro-budget-ms N]
caveman-proxy recovery-store
caveman-proxy version [--json]
```

Configuration is `caveman.yaml` (path via `CAVEMAN_CONFIG`, else `~/.caveman/caveman.yaml`). TLS, token, token-map, OIDC, and mTLS settings never degrade silently — an unreadable setting stops startup.

### WASM (browser)

```js
const r = cavemanCompress("...");
// { output, ratio, tokens_before, tokens_after, token_count_basis,
//   basis, content_type, recovery_handle }
cavemanRetrieve(r.recovery_handle); // { ok, original } | { ok:false, error }
```

### Device auth (SDK)

```ts
import { runCavemanDeviceFlow } from "@caveman-ai/device-auth";

const grant = await runCavemanDeviceFlow({
  baseURL: "https://cloud.example",
  client: "caveman-cli/5.1.0",
  onCode: (code) => console.log(`Visit ${code.verification_uri}, enter ${code.user_code}`),
});
await grant.acknowledge(); // delivery acknowledgement for durable credentials
```

---

## Requirements

**Verified from source metadata:**

| Component | Requirement |
|---|---|
| Go binaries | Go toolchain (per `go.mod`); stdlib + vendored deps |
| CLI (`@caveman-ai/cli`) | Node `>=22.13` |
| SDK TS (`@caveman-ai/sdk`) | Node `>=22.12` |
| Device auth (`@caveman-ai/device-auth`) | Node `>=22.13` |
| Pi extension (`@caveman-ai/pi`) | Node `>=22.13`; peer deps `@earendil-works/pi-ai`, `@earendil-works/pi-coding-agent`, `typebox` |
| SDK Python (`caveman-sdk`) | Python `>=3.11`, no runtime dependencies |
| Subagent tax | Node `>=18.17` |
| Docker image | Distroless base, uid `65532` |
| Browser driver | Chrome/Chromium (headless or headful) |

CLI dev dependencies include `@clack/prompts@1.8.1`, `esbuild@0.28.2`, `typescript@5.9.3`, `@types/node@24.19.2`. The proxy has no cloud dependencies for its core lifecycle. Optional extras conceptually include Postgres for the middleware store and a managed gateway.

> Note: an earlier Black-style document in the provided material is unrelated to Caveman and was **ignored** here. Any Python-runtime details (3.11–3.15, `click`, `pathspec`, etc.) belong to that unrelated project and are **not** Caveman requirements.

---

## Architecture

Caveman is organized as a multi-language monorepo:

- **Go core** — compression engine, CCR store, proxy, MCP servers, browser driver, shrinker, durable memory, WASM build, evals.
- **TypeScript CLI** — thin wrapper around the Go binaries; handles agent wiring, harness adapters, config, device login, and Cloud commands.
- **Native harness adapters** — per-agent modules under `packages/cli/src/harnesses/` (claude, codex, gemini, opencode, hermes, kilo, openclaw, qwen, pi, aider) implementing a shared `HarnessAdapter` interface.
- **Plugins/extensions** — OpenCode plugin (`src/plugins/opencode`), Pi extension (`packages/pi-extension`), Vim-style integrations via hooks.
- **MCP layer** — shared framing (`mcp`), tools (`mcp.EngineTools`, `memTools`, `browse.BrowserTools`), and Code-Mode gateway (`mcp/codemode`).
- **CCR (content-addressable recovery)** — durable store backing recovery handles; shared across proxy, MCP, engine, memory, and browser.
- **SDKs & skills** — TypeScript/Python SDKs, device auth, and agent skills (`caveman-learn`, `caveman-explore`).

Data flow (simplified):

```
Agent ──(native hooks / proxy)──▶ caveman-proxy ──▶ engine ──▶ CCR store
                                       │                        ▲
                                       ├──▶ cavemem (durable memory)
                                       ├──▶ caveman-browse (CDP)
                                       └──▶ cloudlink (optional managed gateway)
Agent ──(MCP)──▶ caveman-mcp ──▶ engine ──▶ CCR store (caveman_retrieve)
```

---

## Project Structure

```
.
├── action/                       # GitHub Action implementation (main.py)
├── autoload/  plugin/            # Vim integration (black.vim)
├── browse/                       # CDP browser driver + MCP server
│   └── cmd/caveman-browse/
├── deploy/                       # docker-compose.yml (+ Postgres profile)
├── engine/                       # Compression engine (Go)
│   ├── ccr/                      # Content-addressable recovery store
│   ├── compressors/              # Compressor registry + capability manifest
│   ├── evals/                    # Eval fixtures/runner
│   ├── pixel/                    # Pixel rendering
│   ├── tokens/                   # Token counting
│   └── cmd/caveman-engine/       # engine CLI
│   └── cmd/caveman-wasm/         # Browser/WASM build
├── mcp/                          # MCP framing + tools
│   ├── codemode/                 # Code-Mode gateway
│   └── cmd/caveman-mcp/          # MCP server
│   └── cmd/cavemem/              # Durable memory server + CLI
├── mem/                          # Durable memory store (Store, Options)
├── proxy/                        # Byte-safe proxy (Go)
│   ├── internal/                 # cloudlink, config, identity, nativehook,
│   │                             # nativeruntime, runstate, sessionusage,
│   │                             # standalone, store, securehome
│   └── cmd/caveman-proxy/        # proxy CLI
├── shrink/                       # Tool-catalog shrinker
│   └── cmd/caveman-shrink/
├── shared/platform/              # env, redact helpers
├── packages/
│   ├── cli/                      # @caveman-ai/cli (Node)
│   │   ├── src/harnesses/        # Per-agent adapters
│   │   ├── src/modules/          # cloud, onboard, apply, registry, status…
│   │   └── tests/
│   ├── device-auth/              # @caveman-ai/device-auth
│   ├── pi-extension/             # @caveman-ai/pi
│   ├── sdk/
│   │   ├── typescript/           # @caveman-ai/sdk
│   │   └── python/               # caveman-sdk
│   └── subagent-tax/             # Prefix measurement tool
├── skills/
│   ├── caveman-learn/            # Consent-gated learn/apply skill
│   └── caveman-explore/          # Read-only FastContext exploration skill
├── src/plugins/opencode/         # OpenCode 1.x/2.x plugin
├── profiling/  scripts/          # Benchmarks, fuzzing, release tooling
├── Dockerfile
├── CHANGES.md
├── CONTRIBUTING.md
├── SECURITY.md
├── AUTHORS.md
├── LICENSE
└── NOTICE
```

> **Note:** the `action/`, `autoload/`, `plugin/`, and `profiling/` entries above reflect the *unrelated* Black project's structure and are **not** confirmed for Caveman. The confirmed Caveman directories from the source are the Go packages (`browse`, `engine`, `mcp`, `mem`, `proxy`, `shrink`, `shared`), `packages/*`, `skills/*`, `src/plugins/opencode`, `deploy/`, and the root docs listed (`CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`, `NOTICE`, `Dockerfile`). Everything else should be treated as illustrative until confirmed.

---

## Development

- Go: build/test each `cmd/*` package with the module's toolchain. The engine has `guardInternalError` for panic-to-exit-code conversion and a 64 MiB stdin cap.
- Node: each package has `build`, `lint` (`tsc --noEmit`), and `test` scripts. The CLI test script generates binaries, bundles delegates/TUI/Pi extension, then runs `node --test` with `--test-force-exit --test-concurrency=4`.
- Python SDK: `pytest` with `testpaths = ["tests"]`; packages `caveman_cloud` and `caveman_cloud.middleware`, typed via `py.typed`.
- Pi extension tests: `protocol`, `provider`, `provider-compat`, `recovery`, `portable-command`, `integration` runtime suites.
- Device auth: `node --test tests/*.test.mjs` after `tsc`.
- Release: the proxy exposes `version [--json]`, and each binary answers a `caveman.<component>.version.v1` schema with a `capabilities` list so wrappers can probe what a build supports.

---

## Contributing

See `CONTRIBUTING.md` and `SECURITY.md` in the repository. Guidelines inferred from the codebase:

- Preserve the **fail-open / byte-safe** contract: never fail a request when the original bytes can be forwarded.
- Never claim verified savings; label results `inferred` with a `basis` and `token_count_basis`.
- Keep secrets out of logs (the proxy uses `redact.SlogReplaceAttr`; identity/TLS errors must not echo secrets).
- Add new harness integrations as adapter modules under `packages/cli/src/harnesses/` rather than editing the CLI core.
- New MCP tools should follow the existing tool schema/result conventions (`mcp.ObjectSchema`, `mcp.ToolText`, `mcp.ToolError` with `cave_*` codes).
- Bump the binary `version` via `-ldflags "-X main.version=..."` and keep the `version --json` capabilities list accurate.

---

## Security

From `SECURITY.md` conventions and the proxy implementation:

- Only the latest non-prerelease version is supported.
- Inbound proxy requests are gated by token, token-map, OIDC, or mTLS; the compose file **requires** `CAVEMAN_AUTH_TOKEN` and ships **no default token**.
- TLS client certificates are re-verified per request; rotated tokens/certs apply via file watch or SIGHUP.
- The proxy's run-state file is validated against the live listener's instance token so a stale or foreign listener cannot open the recovery gate.
- Report vulnerabilities through the project's security contact rather than public issues.

---

## License

Licensed under the **Apache License 2.0**. See `LICENSE` and `NOTICE` in the repository.

---

## Authors & Contact

Maintained by **Julius Brussee** and contributors. See `AUTHORS.md`.

- Repository: https://github.com/JuliusBrussee/caveman
- Issues: https://github.com/JuliusBrussee/caveman/issues
- Homepage: https://getcaveman.dev
- Docs: https://docs.caveman.so

---

## Package Metadata

| Package | Name | Version | Runtime | Notes |
|---|---|---|---|---|
| CLI | `@caveman-ai/cli` | `5.1.0` | Node `>=22.13` | bins `caveman`, `cave`; no runtime deps |
| SDK (TS) | `@caveman-ai/sdk` | `1.2.0` | Node `>=22.12` | zero-dependency |
| SDK (Py) | `caveman-sdk` | `1.2.0` | Python `>=3.11` | import `caveman_cloud`; no deps |
| Device auth | `@caveman-ai/device-auth` | `0.1.0` | Node `>=22.13` | RFC 8628 flow |
| Pi extension | `@caveman-ai/pi` | `0.4.0` | Node `>=22.13` | peer deps on Pi packages + typebox |
| Subagent tax | `subagent-tax` | `0.1.0` | Node `>=18.17` | bin `subagent-tax` |
| Skill: learn | `@caveman/skill-caveman-learn` | `1.0.0` | — | private |
| Skill: explore | `@caveman/skill-caveman-explore` | `1.0.0` | — | private |
| OpenCode plugin | `caveman-opencode-plugin` | `0.1.0` | — | private |

Go binaries report their own `version` (default `"dev"`, overridden at build time) and a `caveman.<component>.version.v1` schema.

---

## Badges

No badge URLs are present in the provided source material, so none are included here. Add them once canonical CI/publish badges exist.