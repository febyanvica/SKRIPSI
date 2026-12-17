# Material UI (monorepo `material-ui`)

Material UI adalah pustaka komponen React open source yang mengimplementasikan Material Design dari Google. Menurut metadata `@mui/material`, pustaka ini komprehensif dan dapat dipakai di produksi langsung dari kotaknya. Repositori ini adalah monorepo (ekosistem NPM) yang berisi paket inti, utilitas, sistem gaya, ikon, codemod, dan paket internal untuk membangun dokumentasi.

> **Status versi:** seluruh paket publik utama di repositori ini bernomor `10.0.0-alpha.0` (pra-rilis). Skrip rilis memakai tag npm `next` (`code-infra publish --github-release --tag next`).

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Paket dalam Monorepo](#paket-dalam-monorepo)
- [Arsitektur](#arsitektur)
- [Pengembangan](#pengembangan)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak dan Penulis](#kontak-dan-penulis)
- [Badges](#badges)
- [Catatan tentang Sumber Informasi](#catatan-tentang-sumber-informasi)

## Fitur Utama

Berdasarkan ekspor di `packages/mui-material/src/index.js`, `@mui/material` menyediakan:

- **Komponen UI**, antara lain `Accordion`, `Alert`, `AppBar`, `Autocomplete`, `Avatar`, `Badge`, `BottomNavigation`, `Breadcrumbs`, `Button`, `Card`, `Checkbox`, `Chip`, `CircularProgress`, `Dialog`, `Divider`, `Drawer`, `Fab`, `Grid`, `IconButton`, `ImageList`, `LinearProgress`, `Link`, `List`, `Menu`, `Modal`, `Pagination`, `Paper`, `Popover`, `Popper`, `Radio`, `Rating`, `Select`, `Skeleton`, `Slider`, `Snackbar`, `SpeedDial`, `Stack`, `Stepper`, `Switch`, `Table`, `Tabs`, `TextField`, `ToggleButton`, `Tooltip`, dan `Typography`.
- **Transisi**: `Collapse`, `Fade`, `Grow`, `Slide`, `Zoom`.
- **Utilitas dan hook**: `ClickAwayListener`, `CssBaseline`, `ScopedCssBaseline`, `NoSsr`, `Portal`, `TextareaAutosize`, `useMediaQuery`, `usePagination`, `useScrollTrigger`.
- **Tema dan warna** (`@mui/material/styles`, `@mui/material/colors`): `createTheme`, `responsiveFontSizes`, `createStyles`, `adaptV4Theme`, `THEME_ID`, serta palet warna (`red`, `pink`, `purple`, `indigo`, `blue`, `teal`, `green`, `amber`, `orange`, `grey`, `blueGrey`, dan lainnya).
- **Lokalisasi**: modul `@mui/material/locale` dengan banyak berkas bahasa (mis. `amET`, `arEG`, `arSA`, `arSD`, `azAZ`, `beBY`).
- **Dukungan mesin gaya ganda**: Emotion (`@mui/styled-engine`) dan styled-components (`@mui/styled-engine-sc`).
- **Dukungan Pigment CSS** (opsional): lihat peer dependency `@mui/material-pigment-css` dan ekspor `PigmentContainer`, `PigmentGrid`, `PigmentStack`.
- **Integrasi Next.js**: paket `@mui/material-nextjs` dengan entri `v13-pagesRouter`, `v15-appRouter`, dan `v16-appRouter`.
- **Ikon Material Design** sebagai komponen React SVG (`@mui/icons-material`).
- **Codemod** berbasis `jscodeshift` untuk membantu migrasi kode (`@mui/codemod`).
- **MUI System**: utilitas CSS untuk membangun desain kustom (`Box`, `Container`, `Grid`, `Stack`, `styled`, `useTheme`, `useMediaQuery`, prop `sx`, dan CSS variables).

## Prasyarat

Untuk **mengembangkan** repositori ini (dari `package.json` root):

| Kebutuhan | Versi |
| --- | --- |
| Node.js | `>=22.23.5` |
| pnpm | `12.25.1` (`packageManager` dan `engines`) |

Untuk **memakai** paket sebagai pustaka (dari `peerDependencies`):

| Kebutuhan | Rentang versi |
| --- | --- |
| `react` / `react-dom` | `^17.0.0 \|\| ^18.0.0 \|\| ^19.0.0` |
| `@emotion/react` (opsional) | `^11.5.0` |
| `@emotion/styled` (opsional) | `^11.3.0` |
| `styled-components` (untuk `@mui/styled-engine-sc`) | `^6.0.0` |
| `next` (untuk `@mui/material-nextjs`) | `^13.0.0 \|\| ^14.0.0 \|\| ^15.0.0 \|\| ^16.0.0` |

Catatan: `@mui/codemod` menyatakan `engines.node` sebesar `^22.18.0 || >=24.11.0`.

## Instalasi

### Sebagai pengguna pustaka

Perintah instalasi resmi **tidak dapat dipastikan dari kode sumber** (tidak ada README paket atau dokumen instalasi di materi). Yang dapat dipastikan dari `package.json`:

- Nama paket: `@mui/material`, `@mui/system`, `@mui/lab`, `@mui/icons-material`, `@mui/utils`, `@mui/types`, `@mui/styled-engine`, `@mui/styled-engine-sc`, `@mui/material-nextjs`, `@mui/codemod`, `@mui/envinfo`.
- `@mui/material` mensyaratkan `react` dan `react-dom` sebagai peer dependency, serta `@emotion/react` dan `@emotion/styled` sebagai peer dependency opsional.
- Versi saat ini adalah pra-rilis `10.0.0-alpha.0`, dan skrip rilis memakai tag npm `next`.

### Sebagai kontributor (klon dan jalankan lokal)

```bash
pnpm install
pnpm start
```

Skrip `start` di root menjalankan `pnpm install && pnpm docs:dev`.

## Cara Penggunaan

Contoh berikut disusun dari pola ekspor yang terlihat di kode (`packages/mui-material/src/index.js`, field `exports` pada `package.json`, dan `styles/index.js`). Contoh ini bukan salinan dari dokumentasi resmi.

```jsx
import { Button } from '@mui/material';
import { ThemeProvider, createTheme } from '@mui/material/styles';

const theme = createTheme();

export default function App() {
  return (
    <ThemeProvider theme={theme}>
      <Button>Halo</Button>
    </ThemeProvider>
  );
}
```

Field `exports` pada `@mui/material` juga memetakan `"./*"` ke `./src/*/index.js`, sehingga impor per modul (misalnya `@mui/material/styles`, `@mui/material/colors`, `@mui/material/locale`, `@mui/material/utils`) tersedia. Entri khusus lain yang terdaftar: `./Grid`, `./Popper`, `./Portal`, `./NoSsr`, `./transitions`, `./useMediaQuery`, `./InitColorSchemeScript`, `./themeCssVarsAugmentation`, dan `./version`.

### CLI

- `@mui/codemod` mendaftarkan executable di `./src/codemod.js` (field `bin`).
- `@mui/envinfo` mendaftarkan executable di `./src/envinfo.js` dan "mencatat info lingkungan yang relevan untuk `@mui/*`".

Nama perintah dan argumen CLI keduanya **tidak dapat dipastikan dari kode sumber**.

### Menjalankan skrip pembangkit dokumentasi

`scripts/buildApiDocs/index.ts` menerima opsi berikut:

```bash
# Membangkitkan dokumentasi API
pnpm docs:api:build

# Hanya komponen yang nama berkasnya cocok dengan RegExp
pnpm docs:api:build --grep "Button"

# Keluarkan deskripsi JSDoc mentah (tidak diproses sebagai markdown)
pnpm docs:api:build --rawDescriptions
```

`scripts/buildLlmsDocs/index.ts` membangkitkan dokumentasi yang dioptimalkan untuk LLM (berkas `llms.txt` dan markdown per komponen, dengan demo diganti kode asli dan dokumentasi API ditambahkan):

```bash
pnpm docs:llms:build
```

## Paket dalam Monorepo

### Paket publik (`packages/`)

| Paket | Versi | Deskripsi (dari metadata) |
| --- | --- | --- |
| `@mui/material` | `10.0.0-alpha.0` | Pustaka komponen React yang mengimplementasikan Material Design |
| `@mui/system` | `10.0.0-alpha.0` | Kumpulan utilitas CSS untuk membangun desain kustom secara efisien |
| `@mui/lab` | `10.0.0-alpha.0` | Laboratorium untuk modul Material UI baru |
| `@mui/utils` | `10.0.0-alpha.0` | Fungsi utilitas untuk komponen React |
| `@mui/types` | `10.0.0-alpha.0` | Tipe utilitas untuk Material UI |
| `@mui/styled-engine` | `10.0.0-alpha.0` | Pembungkus API `styled()` untuk Emotion |
| `@mui/styled-engine-sc` | `10.0.0-alpha.0` | Pembungkus API `styled()` untuk styled-components |
| `@mui/private-theming` | `10.0.0-alpha.0` | Konteks tema React privat (dibagi antara `@mui/styles` dan `@mui/material`) |
| `@mui/material-nextjs` | `10.0.0-alpha.0` | Kumpulan utilitas integrasi Material UI dan Next.js |
| `@mui/icons-material` | `10.0.0-alpha.0` | Ikon Material Design sebagai komponen React SVG |
| `@mui/codemod` | `10.0.0-alpha.0` | Skrip codemod untuk Material UI |
| `@mui/envinfo` | `2.0.53` | Mencatat info lingkungan yang relevan untuk `@mui/*` |

Folder berikut ada di struktur, tetapi metadatanya **tidak dapat dipastikan dari kode sumber** yang diberikan: `mui-core-downloads-tracker`, `mui-material-pigment-css`, `mui-stylis-plugin-rtl`, `pigment-css-react`, `pigment-react`.

### Paket internal (`packages-internal/`)

| Paket | Versi | Deskripsi (dari metadata) |
| --- | --- | --- |
| `@mui/internal-core-docs` | `10.0.0-alpha.0` | Blok bangunan dokumentasi MUI |
| `@mui/internal-scripts` | `4.0.0` | Utilitas pendukung build dan pembangkitan dokumentasi (tidak untuk penggunaan umum) |
| `@mui/internal-markdown` | `4.0.0` | Parser markdown MUI (tidak untuk penggunaan umum) |
| `@mui/internal-docs-utils` | `4.0.0` | Utilitas untuk dokumentasi MUI (tidak untuk penggunaan umum) |

Folder `api-docs-builder`, `api-docs-builder-core`, dan `test-utils` juga ada, tetapi metadatanya tidak termasuk dalam materi.

### Isi `@mui/lab`

Ekspor di `packages/mui-lab/src/index.ts` mencakup `LoadingButton`, `LocalizationProvider`, keluarga picker tanggal dan waktu (`DatePicker`, `DateRangePicker`, `DateTimePicker`, `TimePicker`, `MonthPicker`, `YearPicker`, `ClockPicker`, `CalendarPicker`, varian `Desktop*`, `Mobile*`, dan `Static*`), `PickersDay`, `TabContext`, `TabList`, `TabPanel`, keluarga `Timeline*`, `TreeView`, `TreeItem`, `Masonry`, dan `useAutocomplete`.

## Arsitektur

Struktur folder tingkat atas:

```text
.
├── packages/            # Paket publik (material, system, lab, utils, types, ikon, dll.)
├── packages-internal/   # Paket internal untuk docs, build API, markdown, dan skrip
├── scripts/             # Skrip repositori (API docs, LLM docs, a11y scorecard, rilis)
├── netlify/             # Fungsi dan edge function Netlify
├── skills/              # Skill agen (material-ui-nextjs, -styling, -tailwind, -theming)
├── .circleci/           # Konfigurasi CI (config.yml)
├── .agents/ .claude/ .claude-plugin/   # Konfigurasi dan skill untuk agen AI
└── pnpm-workspace.yaml, lerna.json, nx.json, vitest.*.mts, ...
```

Hubungan antarpaket (dari `dependencies` pada `package.json`):

```text
@mui/material ──► @mui/system ──► @mui/styled-engine ──► Emotion (@emotion/*)
      │                 │
      │                 ├──► @mui/private-theming
      │                 ├──► @mui/utils
      │                 └──► @mui/types
      ├──► @mui/utils, @mui/types
      ├──► @mui/core-downloads-tracker
      └──► @popperjs/core, react-transition-group

@mui/lab           ──► @mui/system, @mui/utils, @mui/types (peer: @mui/material)
@mui/icons-material      (peer: @mui/material)
@mui/styled-engine-sc    (peer: styled-components ^6)
@mui/material-nextjs     (peer: next, @emotion/*)
```

Ringkasan peran:

- **`@mui/material`** membangun komponen di atas `@mui/system`, `@mui/utils`, dan `@mui/types`.
- **`@mui/system`** menyediakan `styled`, `Box`, `ThemeProvider`, `createTheme`, utilitas gaya (`spacing`, `palette`, `sizing`, `flexbox`, `cssGrid`, dan lainnya), `sx`, serta penyedia CSS variables.
- **`@mui/styled-engine`** dan **`@mui/styled-engine-sc`** adalah lapisan abstraksi mesin gaya (Emotion atau styled-components).
- **Sistem build**: Lerna dan Nx (`lerna.json`, `nx.json`), dengan build paket memakai `code-infra build-new` (`@mui/internal-code-infra`). Tipe dicek dengan TypeScript, dan pengujian memakai Vitest (termasuk konfigurasi `vitest.config.browser.mts` untuk beberapa paket).

## Pengembangan

Skrip yang terdaftar di `package.json` root:

| Tujuan | Perintah |
| --- | --- |
| Menjalankan situs dokumentasi mode dev | `pnpm docs:dev` (atau `pnpm start`) |
| Build semua paket (tanpa `docs`) | `pnpm build` |
| Build paket publik saja | `pnpm build:public` |
| Pengujian unit (Node) | `pnpm test` atau `pnpm test:node` |
| Pengujian unit (browser) | `pnpm test:browser` |
| Cakupan pengujian | `pnpm test:coverage` |
| Pengujian regresi visual | `pnpm test:regressions` |
| Pengujian e2e | `pnpm test:e2e` |
| Lint JavaScript/TypeScript | `pnpm eslint` |
| Lint CSS dan gaya | `pnpm stylelint` |
| Lint prosa dokumentasi (Vale) | `pnpm valelint` |
| Pengecekan tipe | `pnpm typescript` |
| Pemformatan (Prettier) | `pnpm prettier` atau `pnpm prettier:all` |
| Pengecekan tipe terbangun (attw) | `pnpm test:attw` |
| Pemeriksaan ukuran bundle | `pnpm size:snapshot` |
| Skor aksesibilitas | `pnpm a11y:scorecard` (`pnpm a11y:scorecard:check` untuk memeriksa saja) |
| Membangkitkan proptypes | `pnpm proptypes` |
| Membangkitkan dokumentasi API | `pnpm docs:api` |
| Membersihkan hasil build | `pnpm clean` |

Skrip `test:*` memakai `cross-env TZ=UTC vitest` sebagai dasar. Skrip `docs:*` dan `test:*` merujuk folder `docs/` dan `test/`, yang tidak muncul dalam struktur folder yang diberikan.

Skrip rilis (`release:version`, `release:build`, `release:changelog`, `release:pack`, `release:publish`, `release:publish:dry-run`) tersedia di root. Detail alur rilis **tidak dapat dipastikan dari kode sumber**; folder `.agents/skills/mui-release` dan `.claude/skills/mui-release` ada di struktur.

## Panduan Kontribusi

Struktur repositori memuat dokumen berikut. Isinya tidak termasuk dalam materi, sehingga rinciannya **tidak dapat dipastikan dari kode sumber**:

- `CONTRIBUTING.md` (root)
- `packages/mui-codemod/CONTRIBUTING.md`
- `TYPESCRIPT_CONVENTION.md`
- `AGENTS.md` dan `CLAUDE.md`
- `SECURITY.md`

Yang dapat dipastikan dari `package.json`:

- Laporan masalah: <https://github.com/mui/material-ui/issues>
- Sebelum mengirim perubahan, skrip kualitas yang tersedia adalah `pnpm eslint`, `pnpm typescript`, `pnpm test`, dan `pnpm prettier`. Skrip `test:extended` menjalankan ESLint, pengecekan tipe, dan cakupan pengujian sekaligus.

## Lisensi

MIT, sesuai field `license` pada metadata paket. File `LICENSE` ada di root repositori, tetapi isinya tidak termasuk dalam materi.

## Kontak dan Penulis

- Penulis (field `author`): **MUI Team**
- Repositori: <https://github.com/mui/material-ui>
- Isu: <https://github.com/mui/material-ui/issues>
- Beranda `@mui/material`: <https://mui.com/material-ui/>
- Pendanaan: <https://opencollective.com/mui-org>

Alamat email atau kanal komunitas **tidak dapat dipastikan dari kode sumber**.

## Badges

Tidak dapat dipastikan dari kode sumber. Materi tidak memuat URL badge atau status CI yang bisa dirujuk, sehingga README ini tidak menambahkannya.

## Catatan tentang Sumber Informasi

README ini disusun hanya dari struktur folder, metadata `package.json`, dan berkas kode sumber yang diberikan. Materi dipotong pada batas 150.000 karakter, sehingga sebagian berkas (termasuk isi folder `docs/` dan `test/`, serta sebagian besar berkas sumber komponen) tidak tersedia. Bagian yang bergantung pada berkas tersebut ditandai "tidak dapat dipastikan dari kode sumber".