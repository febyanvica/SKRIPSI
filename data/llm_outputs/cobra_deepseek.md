# cobra

Cobra adalah pustaka Go untuk membangun antarmuka CLI (Command Line Interface) modern yang kuat. Berdasarkan dokumentasi paket pada kode sumber: "Package cobra is a commander providing a simple interface to create powerful modern CLI interfaces. In addition to providing an interface, Cobra simultaneously provides a controller to organize your application code." Komentar pada `cobra.go` juga menyebutkan bahwa perintah-perintahnya "similar to git, go tools and other modern CLI tools inspired by go, go-Commander, gh and subcommand".

## Fitur Utama

Berdasarkan kode sumber yang tersedia, Cobra menyediakan:

- **Struktur perintah dan subperintah** melalui tipe `Command` dengan dukungan `Aliases`, `SuggestFor`, `Short`, `Long`, `Example`, dan `GroupID`.
- **Positional args validation** melalui `PositionalArgs`, termasuk `NoArgs`, `OnlyValidArgs`, `NoDuplicateArgs`, `ArbitraryArgs`, `MinimumNArgs`, `MaximumNArgs`, `ExactArgs`, `RangeArgs`, dan `MatchAll`.
- **Siklus hidup eksekusi** melalui hook `PersistentPreRun`, `PreRun`, `Run`, `PostRun`, dan `PersistentPostRun` (beserta varian `*E` yang mengembalikan error).
- **Flag** berbasis `github.com/spf13/pflag`, termasuk dukungan flag persisten dan normalisasi nama flag global.
- **Flag groups** melalui `MarkFlagsRequiredTogether`, `MarkFlagsOneRequired`, dan `MarkFlagsMutuallyExclusive`, serta validasi melalui `ValidateFlagGroups`.
- **Shell completion** untuk Bash (termasuk `bash_completionsV2.go`), Zsh, Fish, dan PowerShell, dengan dukungan `ValidArgs`, `ValidArgsFunction`, `CompletionFunc`, `RegisterFlagCompletionFunc`, serta `ShellCompDirective` (mis. `ShellCompDirectiveNoSpace`, `ShellCompDirectiveNoFileComp`, `ShellCompDirectiveFilterFileExt`, `ShellCompDirectiveFilterDirs`, `ShellCompDirectiveKeepOrder`).
- **Active Help** melalui `AppendActiveHelp` dan `GetActiveHelpConfig`, dengan variabel lingkungan `<PROGRAM>_ACTIVE_HELP` dan `COBRA_ACTIVE_HELP`.
- **Template kustom** untuk usage, help, dan version melalui `SetUsageTemplate`, `SetHelpTemplate`, `SetVersionTemplate`, `AddTemplateFunc`, dan `AddTemplateFuncs`.
- **Dukungan konteks** melalui `ExecuteContext`, `ExecuteContextC`, `SetContext`, dan `Context`.
- **Saran perintah** berbasis Levenshtein distance (`DisableSuggestions`, `SuggestionsMinimumDistance`).
- **Perilaku khusus Windows** melalui `MousetrapHelpText` dan `MousetrapDisplayDuration` (menggunakan `github.com/inconshreveable/mousetrap`).

## Instalasi

Modul Go ini bernama `github.com/spf13/cobra`. Berdasarkan `go.mod`, proyek menggunakan Go versi 1.15.

```bash
go get github.com/spf13/cobra
```

Dependensi yang tercantum pada `go.mod`:

- `github.com/cpuguy83/go-md2man/v2 v2.0.6`
- `github.com/inconshreveable/mousetrap v1.1.0`
- `github.com/spf13/pflag v1.0.9`
- `go.yaml.in/yaml/v3 v3.0.4`

## Cara Penggunaan

Contoh berikut disusun dari API yang terlihat pada kode sumber. Dokumentasi penggunaan lengkap tersedia di `site/content/user_guide.md` (isi file tidak disertakan dalam materi).

```go
package main

import (
	"fmt"
	"os"

	"github.com/spf13/cobra"
)

var rootCmd = &cobra.Command{
	Use:   "example_program",
	Short: "example_program - contoh CLI",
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

Contoh di atas diadaptasi dari program uji pada `cobra_test.go` (`TestDeadcodeElimination`).

### Validasi Argumen

```go
cmd := &cobra.Command{
	Use:  "c",
	Args: cobra.ExactArgs(2),
	Run:  func(cmd *cobra.Command, args []string) {},
}
```

Tersedia juga `MatchAll` untuk menggabungkan beberapa validator, misalnya `MatchAll(OnlyValidArgs, ExactArgs(2))`.

### Flag Groups

```go
cmd.MarkFlagsRequiredTogether("foo", "bar")
cmd.MarkFlagsOneRequired("baz", "qux")
cmd.MarkFlagsMutuallyExclusive("alpha", "beta")
```

### Completion

```go
cmd.ValidArgsFunction = func(cmd *cobra.Command, args []string, toComplete string) ([]string, cobra.ShellCompDirective) {
	return []string{"one", "two"}, cobra.ShellCompDirectiveNoFileComp
}
```

Generator completion tersedia melalui `GenBashCompletion`, `GenZshCompletion`, `GenFishCompletion`, dan `GenPowerShellCompletion` (beserta varian `*File` dan `*NoDesc`; nama fungsi spesifik dapat dipastikan dari file `*_completions.go`).

### Active Help

```go
comps := cobra.AppendActiveHelp(nil, "Pesan bantuan aktif")
```

## Prasyarat

- Go 1.15 (sesuai `go.mod`).
- Sistem operasi: kode sumber memuat file build-specific `command_win.go` (`//go:build windows`) dan `command_notwin.go` (`//go:build !windows`), sehingga mendukung Windows dan non-Windows.

## Pengembangan

Perintah yang tersedia pada `Makefile`:

| Target | Deskripsi |
|---|---|
| `all` (default) | Menjalankan `fmt` dan `test` |
| `fmt` | Memeriksa format dengan `gofmt -l` |
| `lint` | Menjalankan `golangci-lint run -v` |
| `test` | Menjalankan `go test -v ./...` setelah `install_deps` |
| `richtest` | Menjalankan test dengan `richgo` |
| `install_deps` | `go get -v ./...` |
| `clean` | Menghapus direktori `./bin` |

`Makefile` memberikan peringatan jika `golangci-lint` tidak ditemukan di `PATH`.

## Kontribusi

Berdasarkan `CONTRIBUTING.md`:

- Patuhi code of conduct: bersikap baik dan hormat; pelecehan tidak ditoleransi.
- Pertanyaan dapat diajukan di channel Slack `#cobra`.
- Sebelum membuka issue, periksa issue yang sudah ada; sertakan langkah reproduksi, versi Cobra, dan informasi lingkungan.
- Kontributor akan diminta menandatangani CLA saat mengirim Pull Request.
- Sertakan test yang memadai; jalankan `go test ./...` atau `make test`.
- Pastikan kode terformat dengan menjalankan `make all`.

Langkah cepat kontribusi (dari `CONTRIBUTING.md`): fork proyek, clone, buat branch fitur, lakukan perubahan dan jalankan test, stage, commit, push, lalu buat pull request.

## Keamanan

Berdasarkan `SECURITY.md`:

- Jangan membuat issue atau Pull Request publik untuk kerentanan.
- Laporkan melalui email ke `cobra-security@googlegroups.com` dengan deskripsi, langkah reproduksi, dampak potensial, dan mitigasi yang sudah diidentifikasi.
- Tunggu hingga 7 hari untuk respons awal.
- Perbaikan keamanan umumnya hanya dirilis untuk major release terbaru.
- Informasi CVE diterbitkan sebagai GitHub Security Advisories di `https://github.com/spf13/cobra/security/advisories`.

## Lisensi

Proyek ini dilisensikan di bawah **Apache License, Version 2.0** (lihat `LICENSE.txt`). Header pada file sumber juga menyebutkan "Copyright 2013-2023 The Cobra Authors" dan "Licensed under the Apache License, Version 2.0".

## Maintainer

Berdasarkan file `MAINTAINERS`:

- Maintainer aktif: `spf13`, `johnSchnake`, `jpmcb`, `marckhouzam`
- Inactive: `anthonyfok`, `bep`, `bogem`, `broady`, `eparis`, `jharshman`, `wfernandes`

## Struktur Repositori

```
├── assets
├── site
│   └── content
│       ├── completions
│       ├── docgen
│       ├── active_help.md
│       ├── projects_using_cobra.md
│       └── user_guide.md
├── active_help.go
├── args.go
├── bash_completions.go
├── bash_completionsV2.go
├── cobra.go
├── command.go
├── command_notwin.go
├── command_win.go
├── completions.go
├── fish_completions.go
├── flag_groups.go
├── powershell_completions.go
├── shell_completions.go
├── zsh_completions.go
├── go.mod
├── go.sum
├── LICENSE.txt
├── MAINTAINERS
├── Makefile
├── CONDUCT.md
├── CONTRIBUTING.md
└── SECURITY.md
```

Struktur ini mencerminkan pemisahan antara inti pustaka (`command.go`, `cobra.go`, `args.go`, `flag_groups.go`), implementasi completion per-shell (`*_completions.go`), dukungan active help (`active_help.go`), serta dokumentasi situs di `site/content`.

## Metadata Paket

- **Nama modul:** `github.com/spf13/cobra`
- **Bahasa:** Go
- **Versi Go:** 1.15
- **Versi rilis:** Tidak dapat dipastikan dari kode sumber (tidak ada tag versi pada materi yang diberikan).
- **Dependensi:** lihat bagian Instalasi.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang tercantum pada materi yang diberikan).