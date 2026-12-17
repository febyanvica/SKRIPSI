# Bootstrap

The most popular front-end framework for developing responsive, mobile first projects on the web.

**Version:** 6.0.0-alpha.2 (6.0)

## Description

Bootstrap is a powerful, extensible, and feature-packed frontend toolkit. Build and customize with Sass, utilize prebuilt grid system and components, and bring projects to life with powerful JavaScript plugins.

- Homepage: https://getbootstrap.com/
- Repository: https://github.com/twbs/bootstrap
- Issues: https://github.com/twbs/bootstrap/issues

## Features

- Responsive, mobile-first CSS framework built on Sass
- Prebuilt grid system and layout utilities
- A large set of CSS components (cards, alerts, badges, chips, menus, navs, buttons, forms, and more)
- JavaScript plugins written in TypeScript with ESM output (Alert, Button, Carousel, Collapse, Combobox, Datepicker, Dialog, Drawer, Menu, NavOverflow, OtpInput, Popover, Range, ScrollSpy, Strength, Tab, Toast, Toggler, Tooltip)
- Floating UI integration for positioning (menu, tooltip, popover)
- Theme system with CSS custom properties, `data-bs-theme` light/dark modes, and `color-scheme` support
- Utility API and generated utility classes
- Comprehensive docs site built with Astro + MDX
- Multiple distribution formats: standalone and bundled JS, minified CSS/JS, source maps

## Installation

Bootstrap is distributed via NPM. Install it with:

```sh
npm install bootstrap
```

The package exposes the following entry points (from `package.json` `exports`):

- `bootstrap` → `js/dist/index.js` (types at `js/dist/index.d.ts`)
- `bootstrap/js/dist/*` → compiled JS modules
- `bootstrap/js/src/*` → TypeScript sources
- `bootstrap/dist/js/*` → bundled/standalone JS
- `bootstrap/dist/css/*` → compiled CSS
- `bootstrap/scss/*` → Sass sources

The Sass entry point is `scss/bootstrap.scss` (declared as `sass` in `package.json`). The default stylesheet is `dist/css/bootstrap.css` (declared as `style`).

### Peer dependencies

- `@floating-ui/dom` `^1.8.0`
- `vanilla-calendar-pro` `^3.4.2`

### CDN

Per `config.yml`, the published CDN assets are:

- CSS: `https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/css/bootstrap.min.css`
- JS: `https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/js/bootstrap.min.js`
- JS bundle: `https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/js/bootstrap.bundle.min.js`

## Usage

### JavaScript

The package is ESM-only (`"type": "module"`). Import components from the package root:

```js
import { Alert, Button, Carousel, Collapse, Combobox, Datepicker, Dialog, Menu, NavOverflow, Drawer, Strength, OtpInput, Popover, Range, ScrollSpy, Tab, Toast, Toggler, Tooltip } from 'bootstrap'
```

Data attributes are supported for many components, for example:

- `[data-bs-toggle="button"]` — Button
- `[data-bs-toggle="tab"]` — Tab
- `[data-bs-toggle="dialog"]` — Dialog
- `[data-bs-toggle="drawer"]` — Drawer
- `[data-bs-toggle="menu"]` — Menu

The Menu component requires Floating UI. If it is not available, the constructor throws a `TypeError` stating that Bootstrap's menus require Floating UI.

### Sass

Import the Sass sources via the package `scss/*` export, with `scss/bootstrap.scss` as the full entry point. Additional entry points include `scss/bootstrap-grid.scss`, `scss/bootstrap-reboot.scss`, and `scss/bootstrap-utilities.scss`.

### Build commands

From `package.json` scripts:

| Command | Purpose |
| --- | --- |
| `npm start` | Dev server (watch + docs on port 9001) |
| `npm run dist` | Full CSS + JS build |
| `npm run css` | Compile, prefix, minify CSS |
| `npm run js` | Compile + minify JS |
| `npm run css-lint` | Lint CSS/SCSS |
| `npm run js-lint` | Lint JS/TS |
| `npm run js-typecheck` | Type-check TypeScript |
| `npm run js-test` | Run JS tests (unit + integration) |
| `npm run docs-build` | Build the docs site |
| `npm test` | Full test suite (lint + dist + tests + docs) |

CSS compilation uses Sass; CSS prefixing uses PostCSS; CSS minification uses a build script. JS builds use Rolldown, with Terser for minification and `tsc` for `.d.ts` emission.

## Prerequisites

- Node.js and npm (required for the NPM package and build scripts)
- The repository is an NPM package (`"type": "module"`) with TypeScript sources; the TypeScript config targets ES2022 with `module`/`moduleResolution` set to `nodenext`
- Floating UI (`@floating-ui/dom`) is required at runtime for positioning-based components (menu, tooltip, popover)
- `vanilla-calendar-pro` is a peer dependency

Specific minimum Node.js version: not determinable from the provided source.

## Architecture

The repository is organized as follows:

- `js/src/` — TypeScript sources for components (`alert.ts`, `button.ts`, `carousel.ts`, `collapse.ts`, `combobox.ts`, `datepicker.ts`, `dialog.ts`, `dialog-base.ts`, `drawer.ts`, `menu.ts`, `nav-overflow.ts`, `otp-input.ts`, `popover.ts`, `range.ts`, `scrollspy.ts`, `strength.ts`, `tab.ts`, `toast.ts`, `toggler.ts`, `tooltip.ts`), plus `base-component.ts` and `index.ts`
  - `js/src/dom/` — DOM helpers (event handler, selector engine, manipulator)
  - `js/src/util/` — shared utilities (config, floating-ui helpers, swipe, hash-target, index)
- `scss/` — Sass sources organized into `buttons/`, `content/`, `forms/`, `helpers/`, `layout/`, `mixins/`, `utilities/`, plus root-level component partials (`_alert.scss`, `_badge.scss`, `_card.scss`, `_chip.scss`, `_menu.scss`, `_nav.scss`, `_root.scss`, etc.) and entry points `bootstrap.scss`, `bootstrap-grid.scss`, `bootstrap-reboot.scss`, `bootstrap-utilities.scss`
- `site/` — Documentation site (Astro + MDX) with `data/`, `src/`, `static/`, `astro.config.ts`, `postcss.config.cjs`, `tsconfig.json`
- `nuget/` — NuGet packaging files (`bootstrap.nuspec`, `bootstrap.sass.nuspec`)
- `skills/` — Skill documentation (`SKILL.md` files per topic)
- `.cursor/skills/` — Cursor skill metadata
- Root config: `config.yml`, `eslint.config.js`, `stylelint.config.mjs`, `tsconfig.json`, `pagefind.yml`, `package.json`, `composer.json`, `package.js` (Meteor), `LICENSE`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`

Build output directories (`dist/`, `js/dist/`, `_site/`) are generated and must not be edited.

## Contributing

The repository includes `AGENTS.md` with guidance for contributors. Key points:

- Validate changes with `npm run css-lint`, `npm run js-lint`, `npm run dist`, and `npm run docs-build`
- Keep config files in sync: `config.yml`, `site/src/libs/config.ts`, `build/rolldown.config.mjs`, `build/generate-sri.mjs`, `package.json`
- For rebases/conflicts, favor the base branch structure and layer feature changes on top
- Commit messages: direct, succinct prose explaining why the change was made
- PR descriptions: direct bulleted lists; reference issues with `Fixes #`, `Closes #`, or `Supersedes #`
- Do not edit generated output in `dist/`, `_site/`, or `js/dist/`

A `CODE_OF_CONDUCT.md` file is present in the repository. A `SECURITY.md` file describes how to report security issues via `security@getbootstrap.com`.

## License

MIT. See the `LICENSE` file. Copyright (c) 2011-2026 The Bootstrap Authors.

## Authors and Contact

- Authors: Mark Otto, Jacob Thornton, and Bootstrap contributors
- Author metadata: The Bootstrap Authors (https://github.com/twbs/bootstrap/graphs/contributors)
- X: `getbootstrap`
- Blog: https://blog.getbootstrap.com/
- Open Collective: https://opencollective.com/bootstrap
- GitHub Sponsors: https://github.com/sponsors/twbs

Funding is listed in `package.json` under GitHub Sponsors and Open Collective.

## Package Metadata

- Name: `bootstrap`
- Version: `6.0.0-alpha.2` (`versionShort`: `6.0`)
- License: MIT
- Type: `module` (ESM)
- Keywords: css, sass, mobile-first, responsive, front-end, framework, web
- Sass entry: `scss/bootstrap.scss`
- Style entry: `dist/css/bootstrap.css`
- Composer name: `twbs/bootstrap` (replaces `twitter/bootstrap`)
- Meteor package: `twbs:bootstrap`

Peer dependencies:

- `@floating-ui/dom` `^1.8.0`
- `vanilla-calendar-pro` `^3.4.2`

## Badges

Not determinable from the provided source. No badge definitions appear in the provided files.

## Notes

- The provided material does not include an explicit minimum Node.js version or supported browser list in text form (browserslist data is referenced by build tooling, but its contents were not provided).
- The full `package.json` scripts section extends beyond what was shown; only the scripts visible in the provided source are listed above.
- The `skills/` directory contains per-topic `SKILL.md` files (color system, component, component JS, npm, Parcel, utility API, v4→v6 migration, v5→v6 migration, v6 install, Vite, webpack). Their contents were not provided, so they are not summarized.