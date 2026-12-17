# run_03_create_excel.py
"""
Membuat file hasil_penelitian.xlsx dengan 6 sheet yang sudah terisi
struktur awal (daftar repo, tempat mencatat sesi LLM, penilaian, dll.).
Jalankan sekali saja. Jika file sudah ada, akan ditimpa.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from config import REPOS, MODELS, EXCEL_FILE, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR


# ---------- Style helper ----------
HEADER_FILL = PatternFill("solid", fgColor="4472C4")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
SUBFILL = PatternFill("solid", fgColor="D9E1F2")
THIN = Side(style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_header(ws, n_cols):
    for col in range(1, n_cols + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.freeze_panes = "A2"


def auto_width(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def main():
    wb = Workbook()

    # ===================== SHEET 1: daftar_repo =====================
    ws = wb.active
    ws.title = "daftar_repo"
    headers = ["no", "repo_name", "ecosystem", "github_url", "stars",
               "last_commit_date", "local_path", "human_readme_found",
               "human_readme_file"]
    ws.append(headers)
    style_header(ws, len(headers))
    for i, repo in enumerate(REPOS, 1):
        ws.append([i, repo["name"], repo["ecosystem"], "", "", "",
                   repo["local_path"], "", f"{repo['name']}_human.md"])
    auto_width(ws, [5, 14, 10, 40, 8, 16, 22, 20, 26])

    # ===================== SHEET 2: sesi_generasi_llm =====================
    ws = wb.create_sheet("sesi_generasi_llm")
    headers = ["no", "repo_name", "ecosystem", "model", "platform",
               "model_version_id", "access_date", "prompt_file",
               "output_file", "catatan"]
    ws.append(headers)
    style_header(ws, len(headers))
    row = 1
    for repo in REPOS:
        for model in MODELS:
            row += 1
            ws.append([row - 1, repo["name"], repo["ecosystem"], model,
                       "", "", "",
                       f"prompts/{repo['name']}_prompt.txt",
                       f"llm_outputs/{repo['name']}_{model}.md", ""])
    auto_width(ws, [5, 14, 10, 10, 16, 20, 12, 32, 32, 24])

    # ===================== SHEET 3: penilaian_manusia =====================
    ws = wb.create_sheet("penilaian_manusia")
    headers = ["no", "repo_name", "ecosystem", "model_type",
               "kelengkapan_E1", "kelengkapan_E2", "kelengkapan_avg",
               "kejelasan_E1", "kejelasan_E2", "kejelasan_avg",
               "struktur_E1", "struktur_E2", "struktur_avg",
               "akurasi_E1", "akurasi_E2", "akurasi_avg",
               "kegunaan_E1", "kegunaan_E2", "kegunaan_avg",
               "skor_total"]
    ws.append(headers)
    style_header(ws, len(headers))
    row = 1
    for repo in REPOS:
        # README manusia + 3 LLM = 4 baris per repo
        for tipe in ["manusia"] + MODELS:
            row += 1
            ws.append([row - 1, repo["name"], repo["ecosystem"], tipe,
                       "", "", "", "", "", "", "", "", "",
                       "", "", "", "", "", "", ""])
    auto_width(ws, [5, 14, 10, 12] + [12] * 15 + [10])

    # ===================== SHEET 4: checklist_komponen =====================
    ws = wb.create_sheet("checklist_komponen")
    headers = ["no", "repo_name", "ecosystem", "model_type",
               "deskripsi", "instalasi", "penggunaan", "contoh_kode",
               "fitur_utama", "prasyarat", "kontribusi", "lisensi",
               "kontak", "badges", "metadata", "arsitektur",
               "jumlah_tersedia", "jumlah_berlaku", "persen_kelengkapan"]
    ws.append(headers)
    style_header(ws, len(headers))
    row = 1
    for repo in REPOS:
        for tipe in ["manusia"] + MODELS:
            row += 1
            ws.append([row - 1, repo["name"], repo["ecosystem"], tipe,
                       "", "", "", "", "", "", "", "", "", "", "", "",
                       "", "", ""])
    auto_width(ws, [5, 14, 10, 12] + [10] * 12 + [14, 14, 18])
    # Sheet ini punya 19 kolom -> lebar terlalu banyak, freeze pane oke
    ws.freeze_panes = "E2"

    # ===================== SHEET 5: akurasi_faktual =====================
    ws = wb.create_sheet("akurasi_faktual")
    headers = ["no", "repo_name", "ecosystem", "model_type",
               "kategori_klaim", "klaim_teks",
               "status", "skor", "catatan_verifikasi"]
    ws.append(headers)
    style_header(ws, len(headers))
    ws.append([1, "contoh: requests", "PyPI", "claude", "fungsi/fitur",
               "contoh: 'requests.get() mendukung timeout'",
               "Benar", 1, "diverifikasi di src/requests/api.py baris 45"])
    auto_width(ws, [5, 16, 10, 12, 22, 60, 22, 8, 40])

    # ===================== SHEET 6: ringkasan =====================
    ws = wb.create_sheet("ringkasan")
    headers = ["repo_name", "ecosystem", "model_type",
               "skor_total_manusia", "persen_kelengkapan",
               "akurasi_faktual_persen", "bertscore_f1", "cosine_similarity"]
    ws.append(headers)
    style_header(ws, len(headers))
    row = 0
    for repo in REPOS:
        for tipe in ["manusia"] + MODELS:
            row += 1
            ws.append([repo["name"], repo["ecosystem"], tipe,
                       "", "", "", "", ""])
    auto_width(ws, [16, 10, 12, 20, 22, 22, 14, 18])

    # ===================== SHEET 7: petunjuk =====================
    ws = wb.create_sheet("PETUNJUK")
    petunjuk = [
        ["PETUNJUK PENGGUNAAN FILE INI", ""],
        ["", ""],
        ["Sheet", "Kegunaan"],
        ["daftar_repo", "Daftar 30 repositori. Isi kolom github_url, stars, last_commit_date, human_readme_found (Y/N) setelah selesai clone."],
        ["sesi_generasi_llm", "Catat setiap kali Anda memakai LLM. Wajib isi: platform, model_version_id, access_date."],
        ["penilaian_manusia", "Dua evaluator memberi skor 1-5 untuk 5 aspek. Kolom *_avg = rata-rata E1+E2. skor_total = rata-rata 5 aspek."],
        ["checklist_komponen", "12 komponen: 1 jika ada & sesuai, 0 jika tidak, N/A jika tidak relevan. Isi jumlah_tersedia, jumlah_berlaku, lalu hitung persen."],
        ["akurasi_faktual", "Satu baris per klaim yang diverifikasi. status: Benar (skor 1), Sebagian benar (0.5), Salah/tidak didukung (0), Tidak dapat diverifikasi (kosongkan skor)."],
        ["ringkasan", "Setelah semua sheet terisi, salin angka ringkasan ke sini untuk analisis statistik."],
        ["", ""],
        ["Rumus", ""],
        ["kelengkapan_avg", "= (E1 + E2) / 2"],
        ["skor_total", "= (kelengkapan_avg + kejelasan_avg + struktur_avg + akurasi_avg + kegunaan_avg) / 5"],
        ["persen_kelengkapan", "= (jumlah_tersedia / jumlah_berlaku) * 100"],
        ["akurasi_faktual", "= (N_benar*1 + N_sebagian*0.5 + N_salah*0) / (N_benar + N_sebagian + N_salah) * 100"],
    ]
    for r in petunjuk:
        ws.append(r)
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 110
    ws["A1"].font = Font(bold=True, size=13, color="C00000")
    for cell in ["A3", "B3"]:
        ws[cell].font = Font(bold=True)
        ws[cell].fill = SUBFILL
    for i in range(11, 16):
        ws.cell(row=i, column=1).font = Font(bold=True)
    for row in ws.iter_rows(min_row=3, max_row=15, min_col=1, max_col=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")

    wb.save(EXCEL_FILE)
    print(f"File Excel berhasil dibuat: {EXCEL_FILE}")
    print("Sheet yang tersedia:")
    for s in wb.sheetnames:
        print(f"  - {s}")


if __name__ == "__main__":
    main()