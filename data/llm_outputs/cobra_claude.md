# Cobra

[![Lisensi: Apache 2.0](https://img.shields.io/badge/lisensi-Apache%202.0-blue.svg)](LICENSE.txt)
[![Go](https://img.shields.io/badge/go-%E2%89%A5%201.15-00ADD8.svg)](go.mod)

Cobra adalah pustaka Go (`package cobra`) yang menyediakan antarmuka sederhana untuk membuat aplikasi *command line* (CLI) modern. Selain menyediakan antarmuka, Cobra juga berfungsi sebagai *controller* untuk mengorganisasi kode aplikasi Anda. Gaya perintahnya mirip dengan `git`, perangkat `go`, dan alat CLI modern lainnya.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur dan Struktur Folder](#arsitektur-dan-struktur-folder)
- [Metadata Paket](#metadata-paket)
- [Pengembangan](#pengembangan)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Kebijakan Proyek (User Contract)](#kebijakan-proyek-user-contract)
- [Maintainer dan Kontak](#maintainer-dan-kontak)
- [Lisensi](#lisensi)

## Fitur Utama

- **Perintah dan subperintah bersarang.** Struktur `Command` dapat memiliki perintah anak dan induk, beserta `Aliases`, `SuggestFor`, `Hidden`, dan `Deprecated`.
- **Pengelompokan perintah.** Tipe `Group` (`ID`, `Title`) dan field `GroupID` mengelompokkan subperintah pada keluaran `help`.
- **Validasi argumen posisional** (`PositionalArgs`) dengan fungsi bawaan: `NoArgs`, `ArbitraryArgs`, `OnlyValidArgs`, `NoDuplicateArgs`, `MinimumNArgs`, `MaximumNArgs`, `ExactArgs`, `RangeArgs`, dan `MatchAll` untuk menggabungkan beberapa validator. `ExactValidArgs` ditandai *deprecated*.
- **Hook siklus eksekusi** dengan urutan `PersistentPreRun`, `PreRun`, `Run`, `PostRun`, `PersistentPostRun`, masing-masing dengan varian `E` yang mengembalikan `error`. Tersedia juga `OnInitialize` dan `OnFinalize`.
- **Integrasi flag via `spf13/pflag`**: flag lokal, flag *persistent*, flag turunan (*inherited*), dan `SetGlobalNormalizationFunc`.
- **Grup flag**: `MarkFlagsRequiredTogether`, `MarkFlagsOneRequired`, `MarkFlagsMutuallyExclusive`, serta `ValidateFlagGroups`.
- **Flag `--help` dan `--version`**: bila `Version` diisi, flag `version` ditambahkan otomatis (dan shorthand `v` bila tidak bentrok).
- **Template help, usage, dan version yang dapat diganti**: `SetHelpTemplate`, `SetUsageTemplate`, `SetVersionTemplate`, `SetHelpFunc`, `SetUsageFunc`, `AddTemplateFunc`, dan `AddTemplateFuncs`.
- **Saran perintah** berbasis jarak Levenshtein untuk pesan *unknown command* (dapat dimatikan lewat `DisableSuggestions`, ambang diatur lewat `SuggestionsMinimumDistance`).
- **Opsi global**: `EnablePrefixMatching`, `EnableCommandSorting`, `EnableCaseInsensitive`, dan `EnableTraverseRunHooks`.
- **Shell completion** untuk bash (`bash_completions.go`, `bash_completionsV2.go`), zsh, fish, dan PowerShell:
  - Completion dinamis lewat `ValidArgs` atau `ValidArgsFunction`, serta `RegisterFlagCompletionFunc` untuk flag.
  - Kendali perilaku shell lewat `ShellCompDirective` (`ShellCompDirectiveError`, `NoSpace`, `NoFileComp`, `FilterFileExt`, `FilterDirs`, `KeepOrder`, `Default`).
  - Deskripsi completion (`CompletionWithDesc`), helper `NoFileCompletions` dan `FixedCompletions`.
  - Perintah `completion` bawaan yang dapat dikonfigurasi lewat `CompletionOptions` (`DisableDefaultCmd`, `DisableNoDescFlag`, `DisableDescriptions`, `HiddenDefaultCmd`, `SetDefaultShellCompDirective`).
  - Fungsi pembuat skrip zsh: `GenZshCompletion`, `GenZshCompletionNoDesc`, `GenZshCompletionFile`, `GenZshCompletionFileNoDesc`.
- **Active Help**: pesan bantuan kontekstual yang ditampilkan saat completion lewat `AppendActiveHelp` dan `GetActiveHelpConfig` (dapat dimatikan dengan variabel lingkungan `<PROGRAM>_ACTIVE_HELP` atau `COBRA_ACTIVE_HELP=0`).
- **Kendali I/O**: `SetIn`, `SetOut`, `SetErr`, `SetArgs` (berguna untuk pengujian), dan dukungan `context.Context` (`SetContext`, `ExecuteContext`).
- **Dukungan Windows**: variabel `MousetrapHelpText` dan `MousetrapDisplayDuration` mengatur layar informasi bila CLI dijalankan dari `explorer.exe` (memakai `inconshreveable/mousetrap`).
- **Pembuatan dokumentasi** (man page dan format lain): dependensi `go-md2man` dan `yaml` ada di `go.mod`, dan folder `site/content/docgen` ada di struktur repositori. Detail API-nya **tidak dapat dipastikan dari kode sumber yang diberikan**.

## Prasyarat

- **Go 1.15 atau lebih baru** (sesuai direktif `go` pada `go.mod`).
- Go modules (path modul: `github.com/spf13/cobra`).
- Untuk pengembangan: `gofmt`, dan opsional `golangci-lint` serta `richgo` (lihat [Pengembangan](#pengembangan)).
- Dukungan sistem operasi: kode memiliki varian khusus Windows (`command_win.go`) dan non-Windows (`command_notwin.go`).

## Instalasi

Tambahkan Cobra sebagai dependensi pada proyek Go Anda (path modul diambil dari `go.mod`):

```bash
go get github.com/spf13/cobra
```

Lalu impor di kode Anda:

```go
import "github.com/spf13/cobra"
```

## Cara Penggunaan

Contoh berikut dibuat dari API yang muncul pada kode sumber (`Command`, `Args`, `ExactArgs`, `AddCommand`, `Execute`). Untuk panduan lengkap, lihat `site/content/user_guide.md` di repositori.

```go
package main

import (
	"fmt"
	"os"

	"github.com/spf13/cobra"
)

func main() {
	rootCmd := &cobra.Command{
		Use:   "app",
		Short: "Aplikasi contoh",
	}

	echoCmd := &cobra.Command{
		Use:     "echo [teks]",
		Short:   "Mencetak argumen",
		Aliases: []string{"say"},
		Args:    cobra.MinimumNArgs(1),
		Run: func(cmd *cobra.Command, args []string) {
			fmt.Fprintln(cmd.OutOrStdout(), args)
		},
	}

	rootCmd.AddCommand(echoCmd)

	if err := rootCmd.Execute(); err != nil {
		os.Exit(1)
	}
}
```

### Memakai `RunE` dan hook

```go
cmd := &cobra.Command{
	Use: "serve",
	PersistentPreRunE: func(cmd *cobra.Command, args []string) error {
		// dijalankan sebelum PreRun; diwarisi oleh subperintah
		return nil
	},
	RunE: func(cmd *cobra.Command, args []string) error {
		return nil // kembalikan error bila gagal
	},
}
```

### Validasi argumen

```go
cmd := &cobra.Command{
	Use:  "times <a> <b>",
	Args: cobra.MatchAll(cobra.ExactArgs(2), cobra.OnlyValidArgs),
	ValidArgs: []cobra.Completion{"one", "two"},
	Run:  func(cmd *cobra.Command, args []string) {},
}
```

### Grup flag

```go
cmd.MarkFlagsMutuallyExclusive("json", "yaml") // keduanya tidak boleh dipakai bersamaan
cmd.MarkFlagsRequiredTogether("user", "pass")  // harus diberikan bersamaan
cmd.MarkFlagsOneRequired("json", "yaml")       // minimal salah satu harus diberikan
```

### Shell completion dinamis

```go
cmd.ValidArgsFunction = func(cmd *cobra.Command, args []string, toComplete string) ([]cobra.Completion, cobra.ShellCompDirective) {
	comps := []cobra.Completion{
		cobra.CompletionWithDesc("alpha", "opsi pertama"),
		"beta",
	}
	comps = cobra.AppendActiveHelp(comps, "Pilih salah satu nilai")
	return comps, cobra.ShellCompDirectiveNoFileComp
}
```

Mematikan perintah `completion` bawaan:

```go
rootCmd.CompletionOptions.DisableDefaultCmd = true
```

Cobra juga menyediakan perintah tersembunyi `__complete` dan `__completeNoDesc` yang dipakai skrip completion shell untuk meminta kandidat.

## Arsitektur dan Struktur Folder

Seluruh kode pustaka berada pada satu paket `cobra` di root repositori:

| File / Folder | Peran (berdasarkan isi kode) |
|---|---|
| `command.go` | Tipe `Command`, `Group`, dan seluruh setter/getter, alur eksekusi |
| `command_win.go`, `command_notwin.go` | Kode khusus platform (Windows / non-Windows) |
| `args.go` | Validator argumen posisional (`PositionalArgs`) |
| `flag_groups.go` | Validasi grup flag (required-together, one-required, mutually-exclusive) |
| `cobra.go` | Fungsi template, opsi global, utilitas (`CheckErr`, Levenshtein, dll.) |
| `completions.go` | Mesin completion umum (`ShellCompDirective`, `CompletionOptions`, `__complete`) |
| `bash_completions.go`, `bash_completionsV2.go` | Pembuat skrip completion bash |
| `zsh_completions.go` | Pembuat skrip completion zsh |
| `fish_completions.go` | Pembuat skrip completion fish |
| `powershell_completions.go` | Pembuat skrip completion PowerShell |
| `shell_completions.go` | Fungsi completion lintas shell |
| `active_help.go` | Fitur Active Help |
| `*_test.go` | Pengujian unit untuk masing-masing modul di atas |
| `site/content/` | Dokumentasi: `user_guide.md`, `active_help.md`, `projects_using_cobra.md`, serta subfolder `completions` dan `docgen` |
| `assets/` | Aset repositori (isi tidak dapat dipastikan dari materi) |
| `Makefile` | Target `fmt`, `lint`, `test`, `richtest`, `install_deps`, `clean` |
| `CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `MAINTAINERS`, `LICENSE.txt` | Dokumen tata kelola proyek |

Alur umum: aplikasi membangun pohon `Command` (induk dan anak), lalu `Execute` mengurai argumen dan flag (via `pflag`), memvalidasi `Args` dan grup flag, menjalankan hook, dan memanggil `Run`/`RunE`.

## Metadata Paket

| Item | Nilai |
|---|---|
| Nama modul | `github.com/spf13/cobra` |
| Ekosistem | Go |
| Versi Go minimum | 1.15 |
| Versi rilis pustaka | Tidak dapat dipastikan dari kode sumber (mengikuti tag rilis; lihat [Kebijakan Proyek](#kebijakan-proyek-user-contract)) |

Dependensi langsung (`go.mod`):

| Dependensi | Versi |
|---|---|
| `github.com/cpuguy83/go-md2man/v2` | v2.0.6 |
| `github.com/inconshreveable/mousetrap` | v1.1.0 |
| `github.com/spf13/pflag` | v1.0.9 |
| `go.yaml.in/yaml/v3` | v3.0.4 |

## Pengembangan

Target pada `Makefile`:

```bash
make fmt          # periksa format dengan gofmt
make lint         # jalankan golangci-lint (harus terpasang)
make test         # unduh dependensi lalu jalankan: go test -v ./...
make richtest     # sama seperti test, memakai richgo
make all          # fmt + test
make clean        # hapus direktori ./bin
```

Atau langsung:

```bash
go test ./...
```

## Panduan Kontribusi

Ringkasan dari `CONTRIBUTING.md`:

1. Bersikaplah baik dan hormat kepada komunitas; pelecehan dalam bentuk apa pun tidak ditoleransi.
2. Pertanyaan dapat diajukan di kanal Slack [#cobra](https://gophers.slack.com/archives/CD3LP1199).
3. Sebelum membuat issue, periksa issue yang sudah ada. Untuk bug, sertakan langkah reproduksi, versi Cobra, lingkungan (OS, variabel lingkungan), serta perilaku saat ini vs. yang diharapkan. Untuk fitur, jelaskan fitur dan manfaatnya.
4. Saat mengirim Pull Request, Anda akan diminta menandatangani CLA.
5. Sertakan pengujian yang memadai, dan pastikan format kode benar dengan menjalankan `make all`.

Langkah singkat:

```bash
git clone https://github.com/your_username/cobra && cd cobra
git checkout -b my-new-feature
make test
git add .
git commit -m 'Add some feature'
git push origin my-new-feature
# lalu buat Pull Request
```

## Keamanan

Jangan melaporkan kerentanan lewat issue atau Pull Request publik. Kirim laporan ke `cobra-security@googlegroups.com` dengan menyertakan deskripsi, langkah reproduksi, dampak potensial, dan mitigasi yang sudah Anda ketahui. Maintainer menargetkan respons awal dalam 7 hari. Advisori keamanan dipublikasikan di <https://github.com/spf13/cobra/security/advisories>. Detail lengkap ada di `SECURITY.md`.

## Kebijakan Proyek (User Contract)

Ringkasan dari `CONDUCT.md`:

- Rilis mengikuti [Semantic Versioning](https://semver.org/); rilis minor non-breaking direncanakan per kuartal. Pengguna disarankan memakai rilis, bukan branch master.
- Dua rilis mayor dipertahankan dalam jendela bergerak; rilis N-1 hanya menerima perbaikan bug dan keamanan.
- Deprecasi versi Go atau dependensi hanya terjadi pada rilis mayor.
- Breaking change umumnya diperbolehkan di master tetapi tidak di branch rilis.
- Pengujian CI memakai versi Go yang masih didukung.
- Dokumen tersebut tidak mengikat secara hukum.

## Maintainer dan Kontak

Maintainer aktif (dari berkas `MAINTAINERS`): `spf13`, `johnSchnake`, `jpmcb`, `marckhouzam`.

Kanal komunikasi: GitHub Issues dan Slack [#cobra](https://gophers.slack.com/archives/CD3LP1199). Pelaporan keamanan: `cobra-security@googlegroups.com`.

## Lisensi

Didistribusikan di bawah **Apache License, Version 2.0**. Lihat [LICENSE.txt](LICENSE.txt). Hak cipta: The Cobra Authors (2013-2023, sesuai header berkas sumber).