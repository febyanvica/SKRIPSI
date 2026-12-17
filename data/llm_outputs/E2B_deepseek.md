# E2B

E2B adalah monorepo open source untuk SDK, CLI, dan utilitas yang memberi agen AI *cloud environments* — sandbox terisolasi berbasis Linux untuk menjalankan kode, perintah, dan interaksi desktop. Repositori ini berisi implementasi untuk ekosistem JavaScript/TypeScript dan Python.

> Dokumen ini disusun hanya dari kode sumber, struktur folder, dan metadata paket yang tersedia. Informasi yang tidak dapat dipastikan ditandai secara eksplisit.

---

## Fitur Utama

Berdasarkan kode sumber yang tersedia:

- **Cloud sandbox** — lingkungan Linux terisolasi yang dapat membuat, membaca, menghapus file, menjalankan perintah, dan mengakses internet (`packages/js-sdk/src/sandbox/index.ts`, `packages/python-sdk/e2b/sandbox_sync/main.py`).
- **Sandbox template** — membuat template dari Dockerfile melalui CLI (`e2b template create`) lalu membuat sandbox dari template tersebut (`packages/cli/src/commands/index.ts`).
- **Manajemen sandbox** — list, connect, info, kill, pause, resume, logs, metrics, exec, snapshot, fork, port-forward (`packages/cli/src/commands/sandbox/index.ts`).
- **Code Interpreter** — eksekusi kode stateful dengan tipe hasil eksekusi, chart, dan output messaging (`packages/code-interpreter-js/src/index.ts`, package `@e2b/code-interpreter`).
- **Desktop sandbox** — lingkungan desktop di cloud untuk *AI Computer Use*: screenshot, klik mouse, keyboard, dan streaming noVNC (`packages/desktop-js/package.json`, `packages/desktop-python/e2b_desktop/main.py`).
- **Agent Client Protocol (ACP)** — menjalankan agen ACP di dalam sandbox E2B, terhubung ke klien ACP melalui stdin/stdout agen (`packages/acp-js/src/index.ts`, `packages/acp-python/pyproject.toml`).
- **Volume** — manajemen volume dan operasi konten volume: list, makeDir, getInfo, read/write (`packages/js-sdk/src/volume/index.ts`).
- **Secret & workload identity (IAM)** — ekspor `Secret`, `SecretPaginator`, serta opsi `SandboxIamOpts` (`packages/js-sdk/src/index.ts`, docstring `Sandbox.create` versi Python).
- **Network & egress proxy** — opsi `SandboxNetworkOpts`, `ALL_TRAFFIC`, aturan transform per-host (`packages/js-sdk/src/index.ts`, `packages/python-sdk/e2b/sandbox_sync/main.py`).
- **Dockerfile utils** — parser Dockerfile, shell lexer, dan matcher `.dockerignore` yang di-port dari BuildKit dan Moby (`packages/dockerfile-utils-js/package.json`).
- **Git module** — operasi git di dalam sandbox; ditandai `@deprecated` dan disarankan menggunakan `sandbox.commands.run()` (`packages/js-sdk/src/sandbox/git/index.ts`).
- **CLI** — perintah `auth`, `workspace`, `project`, `template`, dan `sandbox` (`packages/cli/src/commands/index.ts`).

---

## Prasyarat

| Komponen | Versi | Sumber |
|---|---|---|
| Node.js (paket JS) | `>=22.19.0` | `packages/js-sdk/package.json`, `packages/cli/package.json`, `packages/acp-js/package.json`, `packages/desktop-js/package.json`, `packages/code-interpreter-js/package.json` |
| Node.js (`@e2b/dockerfile-utils`) | `>=22` | `packages/dockerfile-utils-js/package.json` |
| pnpm | `>=10.16.0 <11` | root `package.json` (`engines`) |
| packageManager | `pnpm@10.34.5` | root `package.json` |
| Python (SDK, ACP, Desktop) | `>=3.11` | `packages/python-sdk/pyproject.toml`, `packages/acp-python/pyproject.toml`, `packages/desktop-python/pyproject.toml` |
| Build backend Python | `uv_build` | `pyproject.toml` masing-masing paket |

Repositori menggunakan **pnpm workspace** (`pnpm-workspace.yaml`, `package.json`) dan workspace `uv` untuk paket Python.

---

## Instalasi

### Dari npm (paket JavaScript/TypeScript)

Nama paket sesuai metadata:

```bash
npm install e2b
# atau
pnpm add e2b
```

Paket lain yang tersedia di ekosistem npm berdasarkan `package.json`:

```bash
npm install @e2b/cli
npm install @e2b/acp
npm install @e2b/desktop
npm install @e2b/code-interpreter
npm install @e2b/dockerfile-utils
```

### Dari PyPI (paket Python)

Nama distribusi sesuai `pyproject.toml`:

```bash
pip install e2b
pip install e2b-acp
pip install e2b-desktop
```

Nama distribusi untuk `code-interpreter-python` dan `dockerfile-utils-python` tidak tercantum secara eksplisit di `pyproject.toml` pada materi yang diberikan — **Tidak dapat dipastikan dari kode sumber**.

### Untuk pengembangan (dari repositori)

Script root tersedia di `package.json`:

```bash
pnpm install
pnpm test          # build js-sdk lalu jalankan test di semua paket
pnpm lint
pnpm typecheck
pnpm format
```

Catatan: perintah `pnpm install` dan struktur workspace dapat dipastikan dari `package.json` dan `pnpm-workspace.yaml`; langkah bootstrap lengkap tidak dijelaskan dalam materi.

---

## Cara Penggunaan

### JavaScript/TypeScript — membuat sandbox

Berdasarkan contoh pada docstring `Sandbox` di `packages/js-sdk/src/sandbox/index.ts`:

```ts
import { Sandbox } from 'e2b'

const sandbox = await Sandbox.create()
```

Contoh dengan template (`packages/js-sdk/src/sandbox/index.ts`):

```ts
const sandbox = await Sandbox.create('<template-name-or-id>')
```

### Python — membuat sandbox

Berdasarkan docstring `Sandbox` di `packages/python-sdk/e2b/sandbox_sync/main.py`:

```python
from e2b import Sandbox

sandbox = Sandbox.create()
```

### ACP agent di sandbox

Berdasarkan contoh di `packages/acp-js/src/index.ts`:

```ts
import { Sandbox } from 'e2b'
import { ACPAgent } from '@e2b/acp'
import { client, methods, PROTOCOL_VERSION } from '@agentclientprotocol/sdk'

const app = client().onNotification(methods.client.session.update, ({ params }) => {
  console.log(params.update)
})
const sandbox = await Sandbox.create('goose')
const agent = new ACPAgent(sandbox, 'goose acp', app)
await agent.start()
await agent.connection.agent.request(methods.agent.initialize, {
  protocolVersion: PROTOCOL_VERSION,
})
const { sessionId } = await agent.connection.agent.request(methods.agent.session.new, {
  cwd: '/home/user',
  mcpServers: [],
})
await agent.connection.agent.request(methods.agent.session.prompt, {
  sessionId,
  prompt: [{ type: 'text', text: 'Create hello.py and run it.' }],
})
await agent.stop()
```

### CLI

Binary CLI bernama `e2b` (`packages/cli/package.json`, `bin`).

Deskripsi program (`packages/cli/src/commands/index.ts`):

> Create sandbox templates from Dockerfiles by running `e2b template create` then use our SDKs to create sandboxes from these templates.

Grup perintah yang tersedia:

| Perintah | Deskripsi | Sumber |
|---|---|---|
| `e2b auth` | authentication commands (`login`, `logout`, `info`, `configure`) | `packages/cli/src/commands/auth/index.ts` |
| `e2b workspace` (`ws`) | work with workspaces (`list`) | `packages/cli/src/commands/workspace/index.ts` |
| `e2b project` (`prj`) | work with projects (`list`, `use`, `info`) | `packages/cli/src/commands/project/index.ts` |
| `e2b template` (`tpl`) | manage sandbox templates (`create`, `list`, `init`, `delete`, `publish`, `unpublish`, `migrate`) | `packages/cli/src/commands/template/index.ts` |
| `e2b sandbox` (`sbx`) | work with sandboxes (`connect`, `info`, `list`, `kill`, `pause`, `resume`, `create`, `logs`, `metrics`, `exec`, `snapshot`, `fork`, `port-forward`) | `packages/cli/src/commands/sandbox/index.ts` |

### Konfigurasi template (`e2b.toml`)

CLI membaca konfigurasi dari `e2b.toml` (`packages/cli/src/config/index.ts`). Skema yang dapat dipastikan:

| Kunci | Tipe | Wajib |
|---|---|---|
| `template_id` | string (min. 1) | ya |
| `template_name` | string | tidak |
| `dockerfile` | string (min. 1) | ya |
| `start_cmd` | string | tidak |
| `ready_cmd` | string | tidak |
| `cpu_count` | integer ≥ 1 | tidak |
| `memory_mb` | integer ≥ 128 | tidak |

Migrasi otomatis tersedia dari kunci lama `id` → `template_id` dan `name` → `template_name`.

---

## Metadata Paket

### JavaScript/TypeScript

| Paket | Versi | Lisensi |
|---|---|---|
| `e2b` (root, private) | — | Tidak tercantum di root `package.json` |
| `e2b` (`packages/js-sdk`) | `2.67.1` | MIT |
| `@e2b/cli` | `2.26.1` | MIT |
| `@e2b/acp` | `0.1.1` | Apache-2.0 |
| `@e2b/desktop` | `2.5.0` | MIT |
| `@e2b/code-interpreter` | `2.9.1` | MIT |
| `@e2b/dockerfile-utils` | `0.1.2` | Apache-2.0 |

Dependensi runtime utama `e2b` (js-sdk): `@bufbuild/protobuf`, `@connectrpc/connect`, `@connectrpc/connect-web`, `@e2b/dockerfile-utils`, `chalk`, `compare-versions`, `glob`, `platform`, `tar`, `undici`.

### Python

| Paket | Versi | Lisensi |
|---|---|---|
| `e2b` | `2.67.1` | MIT |
| `e2b-acp` | `0.1.3` | Apache-2.0 |
| `e2b-desktop` | `2.7.2` | MIT |

Dependensi runtime `e2b` (Python): `python-dateutil`, `wcmatch`, `protobuf-py`, `httpx`, `h2`, `attrs`, `packaging`, `typing-extensions`, `rich`, `connectrpc`, `pyqwest`, `e2b-dockerfile-utils`.

---

## Arsitektur

Struktur folder menunjukkan monorepo dengan paket per bahasa:

```
packages/
├── js-sdk/                  # SDK JS/TS (paket "e2b")
├── python-sdk/              # SDK Python (paket "e2b")
├── cli/                     # CLI (@e2b/cli), binary "e2b"
├── acp-js/                  # @e2b/acp
├── acp-python/              # e2b-acp
├── desktop-js/              # @e2b/desktop
├── desktop-python/          # e2b-desktop
├── code-interpreter-js/     # @e2b/code-interpreter
├── code-interpreter-python/ # (nama distribusi tidak dipastikan)
├── dockerfile-utils-js/     # @e2b/dockerfile-utils
└── dockerfile-utils-python/ # (nama distribusi tidak dipastikan)
```

Komponen pendukung:

- `.changeset/` — manajemen versi & changelog via Changesets.
- `scripts/fetch-spec.sh` — mengambil spesifikasi API (`fetch:api-spec`, `fetch:envd-spec`, `fetch:volume-spec`, `fetch:workspace-spec`).
- `templates/httpbin/e2b.Dockerfile` — contoh Dockerfile template.
- `skills/` — berisi `stripe-projects/SKILL.md` dan `tdd/` (agents, mocking.md, SKILL.md, tests.md).
- `codegen.Dockerfile`, `copybara.Dockerfile` — image untuk codegen dan Copybara.
- `redocly.yaml`, `vitest.*.config.mts`, `tsdown.sdk.config.mts`, `tsconfig.sdk.json` — konfigurasi build/test lintas paket.
- `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `CODEOWNERS` — panduan kontribusi dan kepemilikan kode.

SDK JS dibangun dengan `tsdown` dan `tsc --noEmit`; SDK Python menggunakan `uv_build`. Spesifikasi API di-generate ke `schema.gen.ts` melalui `openapi-typescript` dan `buf generate` (lihat script `generate:*` di `packages/js-sdk/package.json`).

---

## Lisensi

- Paket `e2b` (JS & Python), `@e2b/cli`, `@e2b/desktop`, `e2b-desktop`, `@e2b/code-interpreter`: **MIT**.
- Paket `@e2b/acp`, `e2b-acp`, `@e2b/dockerfile-utils`: **Apache-2.0**.

Setiap paket menyertakan file `LICENSE` di direktorinya. Teks lisensi lengkap tidak disertakan dalam materi — rujuk file `LICENSE` pada repositori.

---

## Kontak / Penulis

Dari metadata `package.json` dan `pyproject.toml`:

- **Author**: FoundryLabs, Inc.
- **Email**: hello@e2b.dev
- **Website**: https://e2b.dev
- **Repositori**: https://github.com/e2b-dev/e2b
- **Bug Tracker**: https://github.com/e2b-dev/e2b/issues

---

## Kontribusi

Repositori menyertakan `CONTRIBUTING.md`, `CODEOWNERS`, `AGENTS.md`, dan `CLAUDE.md`. Isi petunjuk kontribusi tidak disertakan dalam materi yang diberikan — **Tidak dapat dipastikan dari kode sumber**. Untuk panduan teknis, lihat file tersebut di repositori.

Script pengembangan yang tersedia di root `package.json`:

```bash
pnpm test
pnpm lint
pnpm typecheck
pnpm format
pnpm changeset
```

---

## Badges

Tidak dapat dipastikan dari kode sumber — tidak ada badge atau URL badge yang tercantum dalam materi.