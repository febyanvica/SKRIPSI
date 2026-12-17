# dep

`dep` is a tool for managing dependencies for Go projects. It serves as a prototype dependency management library, utilizing `Gopkg.toml` for manifests and `Gopkg.lock` for lock files to ensure reproducible builds.

## Prerequisites

- **Go**: Version 1.9 or higher (CI tests against Go 1.11; support for Go 1.8 was dropped in v0.5.0).
- **Version Control Systems**: Git, Bazaar (`bzr`), and Mercurial (used by the solver for fetching dependencies).

## Installation

### Using the install script (Recommended)

You can install the latest release of `dep` using the provided shell script:

```sh
curl https://raw.githubusercontent.com/golang/dep/master/install.sh | sh
```

**Environment Variables for Installation:**
- `INSTALL_DIRECTORY`: Defaults to `$GOPATH/bin`.
- `DEP_RELEASE_TAG`: Defaults to fetching the latest release.
- `DEP_OS`: Use a specific value for OS (mostly for testing).
- `DEP_ARCH`: Use a specific value for ARCH (mostly for testing).

### From Source

```sh
git clone https://github.com/golang/dep.git
cd dep
make build
make install
```

## Usage

`dep` provides several commands to manage your project's dependencies.

```text
Usage: "dep [command]"

Commands:
  init      set up a new project
  status    print the status of the project's dependencies
  ensure    ensure a dependency is inside the vendor directory
  prune     prune the vendor directory
  version   show the dep version information
  check     check if imports, Gopkg.toml, Gopkg.lock, and vendor are in sync
```

### Examples

```sh
dep init                               # set up a new project
dep ensure                             # install the project's dependencies
dep ensure -update                     # update the locked versions of all dependencies
dep ensure -add github.com/pkg/errors  # add a dependency to the project
```

Use `dep help [command]` for more information about a command.

### Environment Variables

- `DEPCACHEDIR`: Override the cache directory location (default: `$GOPATH/pkg/dep`).
- `DEPCACHEAGE`: Enable opt-in persistent caching by setting a duration (e.g., `24h`).
- `DEPPROJECTROOT`: Supersede GOPATH deduction and explicitly set the current project's root.
- `DEPNOLOCK`: Disable SourceManager lock.

## Main Features

- **Manifest and Lock Files**: Uses `Gopkg.toml` for dependency constraints and `Gopkg.lock` for locked versions and hash digests of vendor contents.
- **Pruning Options**: Automatically prunes nested vendor directories, unused packages, non-Go files, and Go test files.
- **Importers**: Supports importing configurations from other dependency managers, including `glide`, `glock`, `godep`, `govend`, `govendor`, `gvt`, and `vndr`.
- **Verification**: Hash digests of vendor contents are stored in `Gopkg.lock` to verify integrity and avoid unnecessary rewrites.
- **Status and Check**: `dep status` lists dependencies and out-of-date projects. `dep check` quickly reports if the project is out of sync (useful for CI).
- **Persistent Caching**: Opt-in persistent caching via the `DEPCACHEAGE` environment variable.

## Architecture

The repository is structured as follows:

- `cmd/dep/`: The CLI entry point and subcommands (`init`, `ensure`, `status`, `check`, `prune`, `version`).
- `gps/`: The Go Packaging Solver library, which handles the core dependency resolution logic, version queues, and source management.
- `internal/`: Internal packages, including filesystem utilities (`fs`), feedback mechanisms, and importers for other dependency tools.
- `hack/`: Scripts for building, testing, linting, and validating licenses.
- `website/`: Docusaurus-based documentation website source.
- **Root Directory**: Core library files defining the context, manifest, lock, project, and analyzer structures.

## Package Metadata

- **Name**: `dep`
- **Dependencies** (from `Gopkg.toml`):
  - `github.com/Masterminds/semver` (branch `2.x`)
  - `github.com/Masterminds/vcs` (`1.11.0`)
  - `github.com/pelletier/go-toml` (`1.2.0`)
  - `github.com/pkg/errors` (`0.8.0`)
  - `github.com/boltdb/bolt` (`1.0.0`)
  - `github.com/jmank88/nuts` (`0.3.0`)

## Contributing

Contributions are welcome. Please refer to the following files in the repository for guidelines:
- `CONTRIBUTING.md`: Contribution guidelines.
- `CODE_OF_CONDUCT.md`: Code of conduct.
- `MAINTAINERS.md`: List of maintainers.

To run tests and validations locally, use the provided Makefile targets:
```sh
make validate
make test
```

## License

This project is licensed under the BSD-style License.

Copyright (c) 2014 The Go Authors. All rights reserved.

Use of this source code is governed by a BSD-style license that can be found in the `LICENSE` file.

## Authors

This source code was written by The Go Authors. The master list of contributors is in the main Go distribution, visible at http://tip.golang.org/CONTRIBUTORS.