"""
Membandingkan skor rata-rata 7 aspek README manusia dan LLM.
Skala penilaian sumber: 0-3. Nilai dinormalisasi menjadi 0-100 dan dibulatkan ke bilangan bulat.
Selisih_vs_manusia_poin = skor bulat LLM - skor bulat manusia.

Jalankan dari folder proyek yang memiliki config.py:
    python manusia_vs_llm.py

Sumber data: EXCEL_FILE, sheet "penilaian_manusia".
Output: BASE_DIR / "manusia_vs_llm.xlsx"
"""
from openpyxl import Workbook, load_workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter

from config import EXCEL_FILE, BASE_DIR

ASPEK = [
    "clarity_avg",
    "completeness_avg",
    "installation_avg",
    "usage_avg",
    "examples_avg",
    "technical_accuracy_avg",
    "organization_readability_avg",
]
MODEL = ("manusia", "claude", "qwen", "deepseek")
SKOR_MAKS = 3.0
OUT_FILE = BASE_DIR / "manusia_vs_llm.xlsx"


def normalisasi_100(nilai):
    """Ubah skor 0-3 menjadi 0-100; nilai kosong tetap None."""
    if not isinstance(nilai, (int, float)):
        return None
    return int(round(max(0, min(100, float(nilai) / SKOR_MAKS * 100))))


def rata_rata(nilai):
    nilai_valid = [x for x in nilai if x is not None]
    return int(round(sum(nilai_valid) / len(nilai_valid))) if nilai_valid else None


def beri_format_header(ws):
    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor="4472C4")
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 36
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = ws.dimensions


def main():
    sumber = load_workbook(EXCEL_FILE, data_only=True)
    if "penilaian_manusia" not in sumber.sheetnames:
        raise ValueError("Sheet 'penilaian_manusia' tidak ditemukan di file sumber.")

    ws_src = sumber["penilaian_manusia"]
    headers = [ws_src.cell(1, c).value for c in range(1, ws_src.max_column + 1)]
    wajib = ["repo_name", "ecosystem", "model_type", *ASPEK]
    tidak_ada = [h for h in wajib if h not in headers]
    if tidak_ada:
        raise ValueError(f"Kolom berikut tidak ditemukan: {tidak_ada}")
    kolom = {h: headers.index(h) + 1 for h in wajib}

    # Simpan data berdasarkan repo dan model; nilai yang dipakai adalah *_avg.
    data = {}
    for r in range(2, ws_src.max_row + 1):
        repo = str(ws_src.cell(r, kolom["repo_name"]).value or "").strip()
        model = str(ws_src.cell(r, kolom["model_type"]).value or "").strip().lower()
        eco = str(ws_src.cell(r, kolom["ecosystem"]).value or "").strip()
        if not repo or model not in MODEL:
            continue
        data.setdefault(repo, {"ecosystem": eco})[model] = {
            aspek: ws_src.cell(r, kolom[aspek]).value for aspek in ASPEK
        }

    wb = Workbook()
    ws = wb.active
    ws.title = "perbandingan_aspek_100"
    ws.append([
        "repo_name", "ecosystem", "aspek",
        "manusia_avg", "claude_avg", "qwen_avg", "deepseek_avg",
        "manusia_nilai_100", "claude_nilai_100", "qwen_nilai_100",
        "deepseek_nilai_100",
        "claude_vs_manusia_poin", "qwen_vs_manusia_poin",
        "deepseek_vs_manusia_poin",
    ])

    for repo, item in data.items():
        for aspek in ASPEK:
            raw = {
                model: item.get(model, {}).get(aspek)
                if isinstance(item.get(model), dict) else None
                for model in MODEL
            }
            nilai = {model: normalisasi_100(raw[model]) for model in MODEL}
            gap = {
                model: int(nilai[model] - nilai["manusia"])
                if nilai[model] is not None and nilai["manusia"] is not None else None
                for model in ("claude", "qwen", "deepseek")
            }
            ws.append([
                repo, item["ecosystem"], aspek.replace("_avg", ""),
                raw["manusia"], raw["claude"], raw["qwen"], raw["deepseek"],
                nilai["manusia"], nilai["claude"], nilai["qwen"], nilai["deepseek"],
                gap["claude"], gap["qwen"], gap["deepseek"],
            ])

    beri_format_header(ws)
    widths = [22, 12, 28, 13, 13, 13, 14, 18, 17, 17, 19, 23, 23, 25]
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    # Kolom skor sumber (*_avg) tetap menampilkan 2 desimal;
    # skor normalisasi dan selisih ditampilkan sebagai bilangan bulat.
    for row in ws.iter_rows(min_row=2, min_col=4, max_col=7):
        for cell in row:
            cell.number_format = "0.00"
    for row in ws.iter_rows(min_row=2, min_col=8, max_col=14):
        for cell in row:
            cell.number_format = "0;[Red]-0;0"
    ws.conditional_formatting.add(
        f"H2:K{ws.max_row}",
        ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                       mid_type="num", mid_value=50, mid_color="FFEB84",
                       end_type="num", end_value=100, end_color="63BE7B")
    )

    # Ringkasan: rata-rata skor normalisasi tiap aspek untuk seluruh repositori.
    ws2 = wb.create_sheet("ringkasan_perbandingan")
    ws2.append([
        "aspek", "rata_manusia_100", "rata_claude_100", "rata_qwen_100",
        "rata_deepseek_100", "claude_vs_manusia_poin",
        "qwen_vs_manusia_poin", "deepseek_vs_manusia_poin",
    ])
    for aspek in ASPEK:
        daftar = {model: [] for model in MODEL}
        for item in data.values():
            for model in MODEL:
                nilai_asli = item.get(model, {}).get(aspek) if isinstance(item.get(model), dict) else None
                daftar[model].append(normalisasi_100(nilai_asli))
        avg = {model: rata_rata(daftar[model]) for model in MODEL}
        gap = {
            model: int(avg[model] - avg["manusia"])
            if avg[model] is not None and avg["manusia"] is not None else None
            for model in ("claude", "qwen", "deepseek")
        }
        ws2.append([
            aspek.replace("_avg", ""), avg["manusia"], avg["claude"],
            avg["qwen"], avg["deepseek"], gap["claude"], gap["qwen"], gap["deepseek"],
        ])

    beri_format_header(ws2)
    for i, width in enumerate([28, 20, 20, 20, 22, 25, 25, 27], 1):
        ws2.column_dimensions[get_column_letter(i)].width = width
    for row in ws2.iter_rows(min_row=2, min_col=2, max_col=8):
        for cell in row:
            cell.number_format = "0;[Red]-0;0"
    ws2.conditional_formatting.add(
        f"B2:E{ws2.max_row}",
        ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                       mid_type="num", mid_value=50, mid_color="FFEB84",
                       end_type="num", end_value=100, end_color="63BE7B")
    )

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_FILE)
    print(f"Selesai. {len(data)} repositori diproses.")
    print(f"File hasil: {OUT_FILE}")
    print("Nilai dan selisih ditampilkan sebagai bilangan bulat (0-100 dan poin); selisih positif berarti LLM lebih tinggi dari manusia.")


if __name__ == "__main__":
    main()
