# Cobra

Cobra is a commander providing a simple interface to create powerful modern CLI interfaces. In addition to providing an interface, Cobra simultaneously provides a controller to organize your application code.

Inspired by `go`, `go-Commander`, `gh`, and `subcommand`, Cobra provides:
* Easy subcommand-based CLIs: `app server`, `app fetch`, etc.
* Fully POSIX-compliant flags (including short & long versions)
* Nested subcommands
* Global, local, and cascading flags
* Intelligent suggestions based on Levenshtein distance (e.g., `app srver` -> `app server`)
* Automatic help generation for commands and flags
* Automatic help flag recognition (`-h`, `--help`, etc.)
* Automatically generated shell completions (Bash, Zsh, Fish, PowerShell)
* Command aliases
* Customizable help and usage templates
* Active Help (providing contextual help during shell completion)
* Mousetrap (warning Windows users who double-click the executable via `explorer.exe`)

## Metadata Paket

* **Modul**: `github.com/spf13/cobra`
* **Versi Go**: `1.15` (atau yang lebih baru)
* **Dependensi Utama**:
  * `github.com/cpuguy83/go-md2man/v2` (v2.0.6)
  * `github.com/inconshreveable/mousetrap` (v1.1.0)
  * `github.com/spf13/pflag` (v1.0.9)
  * `go.yaml.in/yaml/v3` (v3.0.4)

## Instalasi

Untuk menggunakan Cobra sebagai pustaka dalam proyek Go Anda, tambahkan melalui Go modules:

```bash
go get github.com/spf13/cobra
```

### Prasyarat
* Go 1.15 atau yang lebih baru.

## Cara Penggunaan

Cobra dibangun berdasarkan struktur *commands*, *arguments*, dan *flags*.

**Commands** mewakili tindakan, **Args** adalah objek yang dimanipulasi, dan **Flags** adalah modifier untuk tindakan tersebut.

### Contoh Dasar

```go
package main

import (
	"fmt"
	"os"

	"github.com/spf13/cobra"
)

var rootCmd = &cobra.Command{
	Use:   "example_program",
	Short: "example_program - test fixture",
	Run: func(cmd *cobra.Command, args []string) {
		fmt.Println("hello world")
	},
}

func main() {
	if err := rootCmd.Execute(); err != nil {
		fmt.Fprintf(os.Stderr, "Whoops. There was an error while executing your CLI '%s'", err)
		os.Exit(1)
	}
}
```

### Validasi Argumen Posisional
Cobra menyediakan validator bawaan untuk argumen posisional melalui tipe `PositionalArgs`:
* `NoArgs`: Mengembalikan error jika ada argumen yang disertakan.
* `OnlyValidArgs`: Mengembalikan error jika ada argumen yang tidak ada dalam daftar `ValidArgs`.
* `ArbitraryArgs`: Tidak pernah mengembalikan error.
* `MinimumNArgs(n)`: Mengembalikan error jika jumlah argumen kurang dari N.
* `MaximumNArgs(n)`: Mengembalikan error jika jumlah argumen lebih dari N.
* `ExactArgs(n)`: Mengembalikan error jika jumlah argumen tidak tepat N.
* `RangeArgs(min, max)`: Mengembalikan error jika jumlah argumen di luar rentang.
* `MatchAll`: Menggabungkan beberapa `PositionalArgs` untuk bekerja secara bersamaan.

### Grup Flag (Flag Groups)
Cobra mendukung validasi grup flag:
* `MarkFlagsRequiredTogether`: Error jika sebagian (tetapi tidak semua) flag dalam grup diatur.
* `MarkFlagsOneRequired`: Error jika tidak ada satupun flag dalam grup yang diatur.
* `MarkFlagsMutuallyExclusive`: Error jika lebih dari satu flag dalam grup diatur.

### Shell Completions & Active Help
Cobra mendukung pembuatan skrip *completion* untuk Bash, Zsh, Fish, dan PowerShell. Fitur **Active Help** memungkinkan pengembang untuk memberikan pesan bantuan kontekstual yang muncul selama proses *completion* di terminal.

## Arsitektur & Struktur Folder

```text
├── assets/                     # Aset proyek
├── site/                       # Dokumentasi situs (user guide, docgen, dll)
│   └── content/
├── active_help.go              # Implementasi Active Help
├── args.go                     # Validator argumen posisional
├── bash_completions.go         # Generator completion Bash
├── cobra.go                    # Utilitas inti dan fungsi template
├── command.go                  # Struct Command dan logika eksekusi
├── command_win.go              # Hook khusus Windows (Mousetrap)
├── command_notwin.go           # Hook untuk non-Windows
├── completions.go              # Logika inti completion dan directive
├── flag_groups.go              # Logika validasi grup flag
├── fish_completions.go         # Generator completion Fish
├── powershell_completions.go   # Generator completion PowerShell
├── shell_completions.go        # Utilitas shell completion
└── zsh_completions.go          # Generator completion Zsh
```

## Panduan Kontribusi

Kami sangat menghargai kontribusi dari komunitas. Silakan merujuk ke [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan lengkap.
* **Komunikasi**: Gunakan GitHub Issues atau bergabung di saluran Slack `#cobra` pada Gophers Slack.
* **Pengujian**: Jalankan pengujian menggunakan `go test ./...` atau `make test`.
* **Format Kode**: Pastikan kode diformat dengan benar menggunakan `gofmt` (jalankan `make fmt` atau `make all`).
* **CLA**: Kontributor akan diminta untuk menandatangani CLA (Contributor License Agreement) saat mengirimkan Pull Request.

## Keamanan

*Maintainers* Cobra menganggap serius masalah keamanan. 
* **JANGAN** membuat *public GitHub issue* atau *Pull Request* untuk kerentanan keamanan.
* Kirimkan laporan ke `cobra-security@googlegroups.com`.
* Lihat [SECURITY.md](SECURITY.md) untuk kebijakan keamanan, proses respons, dan praktik terbaik.

## Kontak & Maintainers

Proyek ini dikelola oleh:
* spf13
* johnSchnake
* jpmcb
* marckhouzam

*(Daftar maintainer tidak aktif juga mencakup: anthonyfok, bep, bogem, broady, eparis, jharshman, wfernandes)*

## Lisensi

Cobra didistribusikan di bawah **Apache License 2.0**. 
Silakan lihat file [LICENSE.txt](LICENSE.txt) untuk melihat teks lisensi lengkap beserta syarat dan ketentuan penggunaan, reproduksi, serta distribusi.