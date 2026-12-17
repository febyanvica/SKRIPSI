# Black

The uncompromising Python code formatter.

## Description

Black is the uncompromising Python code formatter. By using it, you agree to cede control over minutiae of hand-formatting. In return, Black gives you speed, determinism, and freedom from pycodestyle nagging about formatting. You will save time and mental energy for more important matters.

Blackened code looks the same regardless of the project you're reading. Formatting becomes transparent after a while and you can focus on the content instead.

Black makes code review faster by producing the smallest diffs possible.

## Installation

Black is distributed as a PyPI package named `black`.

```console
pip install black
```

Optional extras:

```console
pip install "black[colorama]"   # colored output on Windows
pip install "black[d]"          # blackd server support (aiohttp)
pip install "black[jupyter]"    # Jupyter Notebook formatting support
pip install "black[uvloop]"     # uvloop/winloop event loop support for blackd
```

Build backend requirements (from `pyproject.toml`):

```console
pip install hatch-fancy-pypi-readme "hatch-vcs>=0.3.0" "hatchling>=1.27.0"
```

## Usage

The `black` console script is exposed via the `black` entry point (`black:patched_main`).

```console
black {source_file_or_directory}
```

The GitHub Action runs Black with these defaults (from `action.yml`):

```yaml
options: "--check --diff"
src: "."
jupyter: false
```

Example options and source configuration:

```console
black --check --diff .
```

Example `pyproject.toml` configuration (from the repository's own `[tool.black]` section):

```toml
[tool.black]
line-length = 88
target-version = ["py310"]
include = '\.pyi?$'
extend-exclude = '''
/(
    tests/data/
    | profiling/
)
'''
unstable = true
```

Jupyter notebooks can be formatted by installing the `jupyter` extra and passing `.ipynb` files; notebook magic handling is implemented in `src/black/handle_ipynb_magics.py`.

### Additional entry points

- `blackd` — HTTP server, exposed as `blackd:patched_main [d]`
- `blackd-format` — standard-library-only command-line client for blackd, exposed as `blackd_format:main`, capable of formatting several files in parallel
- `validate_pyproject.tool_schema` entry point: `black = "black.schema:get_schema"`

## Main features

- Deterministic, uncompromising Python code formatting.
- Python version targeting through `TargetVersion` (`PY33` through `PY315`), with per-version feature gating (f-strings, assignment expressions, pattern matching, type parameters, t-strings, lazy imports, etc.).
- Stable, preview, and unstable styles (`preview`, `unstable` flags; `Preview` enum with individual features such as `string_processing`, `hug_parens_with_braces_and_square_brackets`, `wrap_long_dict_values_in_parens`, etc.).
- Configuration via `pyproject.toml` (`[tool.black]`), with `--` / `-` normalization of option keys and automatic target-version inference from `project.requires-python`.
- File discovery honoring `.gitignore` (including UTF-8 BOM handling), `--exclude`, `--extend-exclude`, `--force-exclude`, `--include`, and symlink safety (ignores symlinks pointing outside the project root).
- Caching of formatted files with feature-based invalidation (`black.cache`, `BLACK_CACHE_DIR`, `--cache-dir`).
- Jupyter Notebook support via the `jupyter` extra, including IPython magic handling.
- `blackd` HTTP server and `blackd-format` CLI client.
- Vim integration: `plugin/black.vim` and `autoload/black.vim` provide `:Black`, `:BlackUpgrade`, and `:BlackVersion`.
- GitHub Action (`action.yml`, `action/main.py`) that installs Black (optionally reading the version from `pyproject.toml`) and runs it on a source path.
- mypyc-compiled wheels (optional build hook), plus a Docker image.

## Requirements

- Python `>=3.11` (declared in `pyproject.toml` as `requires-python = ">=3.11"`; classifiers list 3.11–3.15).
- Runtime dependencies:
  - `click>=8.0.0`
  - `mypy-extensions>=0.4.3`
  - `packaging>=22.0`
  - `pathspec>=1.0.0`
  - `platformdirs>=2`
  - `pytokens~=0.4.0`
- Optional extras:
  - `colorama = ["colorama>=0.4.3"]`
  - `uvloop` (uvloop on non-Windows, winloop on Windows)
  - `d = ["aiohttp>=3.10"]`
  - `jupyter = ["ipython>=7.8.0", "tokenize-rt>=3.2.0"]`

The Vim plugin requires Vim 7.0+ with Python 3 support and Python 3.11+ to run Black.

## Project structure (architecture)

```
├── action/          # GitHub Action implementation (main.py)
├── autoload/        # Vim autoload script (black.vim)
├── plugin/          # Vim plugin entry point (black.vim)
├── profiling/       # Benchmark scripts (dict/list/mix workloads)
├── scripts/         # Fuzzing, schema generation, release tooling, width tables
├── src/
│   ├── black/       # Core formatter package
│   │   ├── resources/
│   │   ├── __init__.py
│   │   ├── __main__.py
│   │   ├── _width_table.py
│   │   ├── brackets.py
│   │   ├── cache.py
│   │   ├── comments.py
│   │   ├── concurrency.py
│   │   ├── const.py
│   │   ├── debug.py
│   │   ├── files.py
│   │   ├── handle_ipynb_magics.py
│   │   ├── linegen.py
│   │   ├── lines.py
│   │   ├── mode.py
│   │   ├── nodes.py
│   │   ├── numerics.py
│   │   ├── output.py
│   │   ├── parsing.py
│   │   ├── py.typed
│   │   ├── ranges.py
│   │   ├── report.py
│   │   ├── rusty.py
│   │   ├── schema.py
│   │   ├── strings.py
│   │   └── trans.py
│   ├── blackd/      # HTTP server (client.py, middlewares.py, __main__.py)
│   ├── blackd_format/  # CLI client for blackd
│   ├── blib2to3/    # Vendored lib2to3 fork (pgen2, Grammar.txt, pytree.py)
│   └── _black_version.pyi
├── action.yml
├── AUTHORS.md
├── CHANGES.md
├── CITATION.cff
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE
├── pyproject.toml
├── SECURITY.md
└── tox.ini
```

The core formatter lives in `src/black`, built around a `Visitor`-based traversal of the `blib2to3` parse tree (`nodes.py`, `lines.py`, `linegen.py`, `brackets.py`, `comments.py`, `strings.py`, `numerics.py`, `trans.py`). Configuration and target-version logic live in `mode.py` and `files.py`; file-level orchestration and caching in `files.py` and `cache.py`.

## Development

Test environments are defined in `tox.ini`:

```console
tox
```

Notable tox environments:

- `py{311,312,313,314,315,py3}` and `ci-py{...}` — full test suite, including Jupyter optional tests
- `fuzz` — property-based testing via `scripts/fuzz.py`
- `run_self` — runs `black --check` on the repository itself
- `generate_schema` — regenerates `src/black/resources/black.schema.json`

Test dependency groups (from `pyproject.toml`):

- `tests = ["pytest>=7.4.3", "pytest-xdist>=3.0.2"]`
- `coverage = ["coverage>=5.3"]`
- `cov-tests` = coverage + tests + `pytest-cov>=4.1.0`
- `fuzz` = coverage + `hypothesis` + `hypothesmith`
- `tox = ["tox>=4.22"]`
- `docs` = `furo`, `myst-parser`, `sphinx-copybutton`, `sphinx`, `sphinxcontrib-programoutput`

Docker image build (from `Dockerfile`, base `python:3.15-slim`):

```console
docker build -t black .
docker run --rm -v "$PWD:/src" black --check /src
```

The Docker image installs `"black[colorama,d,uvloop]"` and defaults to the `black` command.

## Contributing

See `CONTRIBUTING.md` and the [contributing documentation](https://black.readthedocs.io/en/latest/contributing/).

```console
python scripts/release.py --help
```

Release tooling (`scripts/release.py`) supports the subcommands `prepare`, `add`, `prerelease`, `version`, and `changes`.

## Security

See `SECURITY.md`:

- Only the latest non-prerelease version is supported.
- To report a security vulnerability, use the [Tidelift security contact](https://tidelift.com/security); Tidelift coordinates fix and disclosure.

## License

MIT License. See `LICENSE` for the full text.

Copyright (c) 2018 Łukasz Langa

## Authors and contact

Glued together by [Łukasz Langa](mailto:lukasz@langa.pl).

Maintained with Carol Willing, Carl Meyer, Jelle Zijlstra, Mika Naylor, Zsolt Dollenstein, Cooper Lees, Richard Si, Felix Hildén, Batuhan Taskaya, and Shantanu Jain. A full list of contributors is available in `AUTHORS.md`.

Project links (from `pyproject.toml`):

- Documentation: https://black.readthedocs.io/
- Changelog: https://github.com/psf/black/blob/main/CHANGES.md
- Repository: https://github.com/psf/black
- Issues: https://github.com/psf/black/issues

Citation metadata is provided in `CITATION.cff` (CFF version 1.2.0).

## Package metadata

- Name: `black`
- Description: The uncompromising code formatter.
- License: MIT
- Requires Python: `>=3.11`
- Author: Łukasz Langa <lukasz@langa.pl>
- Keywords: `automation`, `autopep8`, `formatter`, `gofmt`, `pyfmt`, `rustfmt`, `yapf`
- Dynamic fields: `readme`, `version`
- Version source: VCS (`hatch-vcs`), written to `src/_black_version.py`

Version number: not determinable from the provided source (derived dynamically from VCS tags; the `[tool.hatch.version]` section sets `source = "vcs"`).

## Badges

No badge URLs are present in the provided source material.