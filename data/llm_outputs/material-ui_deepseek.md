# material-ui

Repositori monorepo untuk Material UI — kumpulan pustaka komponen React, utilitas, dan alat pendukung yang dikelola dengan pnpm workspace dan Lerna.

Versi paket root: `10.0.0-alpha.0` (private).

## Persyaratan

Berdasarkan `package.json` root:

- Node.js: `>=22.23.5`
- pnpm: `12.25.1` (dideklarasikan melalui `packageManager`)

## Instalasi

```bash
pnpm install
```

Script `start` menjalankan `pnpm install && pnpm docs:dev`.

## Struktur Repositori

```
.
├── packages/            # Paket publik yang dipublikasikan ke NPM
├── packages-internal/   # Paket internal untuk build & docs
├── scripts/             # Skrip build, rilis, dan aksesibilitas
├── skills/              # Materi skill (Next.js, styling, Tailwind, theming)
├── netlify/             # Edge & serverless functions
└── docs/                # (dirujuk oleh script docs:*)
```

## Paket

### Paket publik (`packages/`)

| Paket | Deskripsi |
| --- | --- |
| `@mui/material` | Pustaka komponen React yang mengimplementasikan Google's Material Design. |
| `@mui/lab` | Laboratorium untuk modul Material UI baru (selalu berversi `alpha`). |
| `@mui/system` | Kumpulan utilitas CSS untuk membangun desain kustom dengan cepat. |
| `@mui/icons-material` | Ikon Material Design sebagai komponen React SVG. |
| `@mui/codemod` | Skrip codemod untuk Material UI (jscodeshift). |
| `@mui/envinfo` | Mencatat informasi lingkungan yang relevan untuk `@mui/*`. |
| `@mui/types` | Tipe utilitas untuk Material UI. |
| `@mui/utils` | Fungsi utilitas untuk komponen React. |
| `@mui/private-theming` | Konteks tema React privat yang dipakai bersama `@mui/styles` dan `@mui/material`. |
| `@mui/styled-engine` | Pembungkus API `styled()` untuk Emotion. |
| `@mui/styled-engine-sc` | Varian styled engine (struktur folder tersedia). |
| `@mui/stylis-plugin-rtl` | Plugin Stylis untuk RTL (struktur folder tersedia). |
| `@mui/material-nextjs` | Utilitas integrasi Material UI dengan Next.js. |
| `@mui/material-pigment-css` | Integrasi Material UI dengan Pigment CSS (struktur folder tersedia). |
| `@mui/core-downloads-tracker` | Pelacak unduhan (tanpa `src`, hanya metadata). |
| `pigment-css-react`, `pigment-react` | Paket Pigment (struktur folder tersedia). |

### Paket internal (`packages-internal/`)

- `@mui/internal-scripts` — utilitas pendukung build dan pembuatan docs (mis. `typescript-to-proptypes`, `generate-llms-txt`).
- `@mui/internal-markdown` — parser markdown MUI (dengan loader, prism, dan API page translation loader).
- `@mui/internal-docs-utils` — utilitas untuk docs MUI.
- `@mui/internal-core-docs` — building block dokumentasi.
- `api-docs-builder`, `api-docs-builder-core` — pembangun API docs.
- `test-utils` — utilitas pengujian.

## Komponen `@mui/material`

`@mui/material` mengekspor komponen seperti `Accordion`, `Alert`, `AppBar`, `Autocomplete`, `Avatar`, `Badge`, `Box`, `Button`, `ButtonBase`, `Card`, `Checkbox`, `Chip`, `CircularProgress`, `Container`, `CssBaseline`, `Dialog`, `Divider`, `Drawer`, `Fab`, `FormControl`, `Grid`, `Icon`, `IconButton`, `Input`, `LinearProgress`, `Link`, `List`, `Menu`, `Modal`, `Paper`, `Popover`, `Popper`, `Portal`, `Radio`, `Rating`, `Select`, `Skeleton`, `Slider`, `Snackbar`, `Stack`, `Stepper`, `SvgIcon`, `Switch`, `Tab`, `Table`, `Tabs`, `TextField`, `ToggleButton`, `Toolbar`, `Tooltip`, `Typography`, serta hook seperti `useMediaQuery`, `usePagination`, dan `useScrollTrigger`. Selain itu tersedia ekspor `colors`, `styles`, `locale`, dan `utils`.

Ekspor subpath khusus mencakup antara lain `ButtonBase/TouchRipple`, `zero-styled`, `className`, `ClickAwayListener`, `colors`, `darkScrollbar`, `DefaultPropsProvider`, `generateUtilityClass`, `generateUtilityClasses`, `Grid`, `InitColorSchemeScript`, `internal`, `locale`, `NoSsr`, `OverridableComponent`, `PigmentContainer`, `PigmentGrid`, `PigmentStack`, `Popper`, `Portal`, `TextareaAutosize`, `themeCssVarsAugmentation`, `themeDensityAugmentation`, `transitions`, `Unstable_TrapFocus`, `useLazyRipple`, `useMediaQuery`, `utils`, dan `version`.

## Komponen `@mui/lab`

`@mui/lab` mengekspor antara lain `CalendarPicker`, `ClockPicker`, `DatePicker`, `DateRangePicker`, `DateRangePickerDay`, `DateTimePicker`, `DesktopDatePicker`, `DesktopDateRangePicker`, `DesktopDateTimePicker`, `DesktopTimePicker`, `LoadingButton`, `LocalizationProvider`, `MobileDatePicker`, `MobileDateRangePicker`, `MobileDateTimePicker`, `MobileTimePicker`, `MonthPicker`, `CalendarPickerSkeleton`, `PickersDay`, `StaticDatePicker`, `StaticDateRangePicker`, `StaticDateTimePicker`, `StaticTimePicker`, `TabContext`, `TabList`, `TabPanel`, `TimePicker`, `Timeline` beserta subkomponennya, `TreeItem`, `TreeView`, `YearPicker`, `useAutocomplete`, dan `Masonry`.

## Skrip

Skrip berikut didefinisikan di `package.json` root:

### Build & rilis

- `build` — `lerna run build --ignore docs`
- `build:ci` — build dengan konkurensi 8, tanpa cache Nx
- `build:public` / `build:public:ci` — build paket non-private
- `release:publish` — `code-infra publish --github-release --tag next`
- `release:publish:dry-run` — versi dry-run dari publikasi
- `release:version` — `lerna version ...` lalu `pnpm a11y:scorecard`
- `release:build` — `docs:llms:build` lalu build non-private
- `release:changelog` — `node scripts/releaseChangelog.mjs`
- `release:pack` — `tsx scripts/releasePack.mts`
- `clean` — `pnpm -r exec rm -rf build`

### Dokumentasi

- `docs:api` / `docs:api:build` — generate API docs
- `docs:llms:build` — generate dokumentasi LLM (lihat `scripts/buildLlmsDocs/index.ts`)
- `docs:build` — `docs:llms:build` lalu build docs
- `docs:dev`, `docs:start`, `docs:deploy`, `docs:icons`, `docs:link-check`, `docs:typescript:check`, `docs:create-playground`, `docs:build-color-preview`, `docs:sync-team`, `docs:mdicons:synonyms`

### Pengujian

- `test` / `tc` — menjalankan `test:node`
- `test:unit` — Vitest dengan `TZ=UTC`
- `test:node` — `TEST_SCOPE=node`
- `test:browser` — `TEST_SCOPE=browser`
- `test:coverage` / `test:coverage:html`
- `test:extended` — eslint + typescript + coverage
- `test:attw` — pemeriksaan Are The Types Wrong
- `test:benchmark`, `test:e2e`, `test:e2e:dev`, `test:e2e-website`, `test:e2e-website:dev`
- `test:regressions`, `test:regressions:build`, `test:regressions:dev`, `test:regressions:run`, `test:regressions:server`
- `test:argos`
- `vitest`

### Lint & format

- `eslint` / `eslint:ci`
- `stylelint`
- `prettier` / `prettier:all`
- `valelint` / `vale:fix`

### TypeScript & tipe

- `typescript` / `typescript:ci`
- `typescript:module-augmentation`
- `validate-declarations`
- `proptypes`
- `generate-codeowners`

### Aksesibilitas & lainnya

- `a11y:scorecard` / `a11y:scorecard:check`
- `size:snapshot` / `size:why`
- `extract-error-codes`
- `template:screenshot`
- `deduplicate`

## Dependensi Root

Dependensi runtime: `@netlify/functions`, `@slack/bolt`, `execa`.

DevDependencies utama mencakup antara lain `lerna`, `nx`, `vitest`, `vite`, `eslint`, `prettier`, `stylelint`, `playwright`, `@playwright/test`, `typescript`, `@babel/core`, `react`, `react-dom`, serta perkakas internal MUI (`@mui/internal-code-infra`, `@mui/internal-babel-plugin-minify-errors`, `@mui/internal-test-utils`, dan lain-lain). Daftar lengkap beserta versinya tersedia di `package.json`.

## Menjalankan Pengujian

```bash
pnpm test          # setara pnpm test:node
pnpm test:unit     # Vitest (TZ=UTC)
pnpm test:browser  # Vitest scope browser
pnpm test:coverage # dengan coverage
```

## Kontribusi

Lihat `CONTRIBUTING.md` di root repositori. Panduan tambahan tersedia di `AGENTS.md`, `CLAUDE.md`, dan `TYPESCRIPT_CONVENTION.md`.

## Keamanan

Lihat `SECURITY.md`.

## Lisensi

MIT. Lihat file `LICENSE` di root repositori.