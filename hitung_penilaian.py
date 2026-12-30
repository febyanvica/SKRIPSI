# sync_dan_hitung_penilaian.py
import re
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from config import EXCEL_FILE, REPOS, MODELS, BASE_DIR

# fallback jika file terpisah
ALT = BASE_DIR / "penilaian_manusia.xlsx"
XLSX = EXCEL_FILE if EXCEL_FILE.exists() else ALT

ASPEK = [
    "clarity",
    "completeness",
    "installation",
    "usage",
    "examples",
    "technical_accuracy",
    "organization_readability",
]

def clamp_rubrik(val):
    """Rubrik penilaian manusia adalah 0-3. Nilai di luar itu diralat."""
    if val is None or val == "":
        return None
    try:
        v = float(val)
    except Exception:
        return val
    if v > 3:
        return 3
    if v < 0:
        return 0
    return int(v) if v.is_integer() else v

def main():
    print("Membuka:", XLSX)
    wb = load_workbook(XLSX)

    # 1. Hapus sheet lama yang tidak dipakai lagi (checklist 12 komponen)
    for nama_hapus in ["checklist_komponen"]:
        if nama_hapus in wb.sheetnames:
            del wb[nama_hapus]
            print(f"[HAPUS] sheet '{nama_hapus}'")

    # 2. Pastikan sheet penilaian_manusia ada
    if "penilaian_manusia" not in wb.sheetnames:
        raise ValueError("Sheet penilaian_manusia tidak ditemukan.")
    ws = wb["penilaian_manusia"]

    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    print("Header awal:", headers)

    # Kolom dasar
    col_repo = headers.index("repo_name") + 1 if "repo_name" in headers else 2
    col_eco = headers.index("ecosystem") + 1 if "ecosystem" in headers else 3
    col_model = headers.index("model_type") + 1 if "model_type" in headers else 4

    # Kolom tiap aspek E1/E2
    col_e1 = {}
    col_e2 = {}
    for a in ASPEK:
        h1 = f"{a}_E1"
        h2 = f"{a}_E2"
        if h1 in headers:
            col_e1[a] = headers.index(h1) + 1
        if h2 in headers:
            col_e2[a] = headers.index(h2) + 1

    # Kolom baru yang akan ditambahkan di kanan
    new_cols = []
    for a in ASPEK:
        new_cols.append(f"{a}_avg")
    new_cols += [
        "skor_rata_E1",
        "skor_rata_E2",
        "skor_rata_gabungan",
        "skor_total_7aspek",
        "kategori_akurasi",
    ]

    start_col = ws.max_column + 1
    for i, name in enumerate(new_cols):
        c = start_col + i
        ws.cell(row=1, column=c, value=name)
        cell = ws.cell(row=1, column=c)
        cell.fill = PatternFill("solid", fgColor="2E75B6")
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        headers.append(name)

    # Peta kolom baru
    c_new = {name: headers.index(name) + 1 for name in new_cols}

    # 3. Iterasi baris: bersihkan nilai 0-3, hitung avg & total
    for r in range(2, ws.max_row + 1):
        repo = str(ws.cell(row=r, column=col_repo).value).strip()
        model = str(ws.cell(row=r, column=col_model).value).strip().lower()
        if not repo or not model:
            continue

        vals_e1 = []
        vals_e2 = []
        vals_avg = []

        for a in ASPEK:
            v1 = ws.cell(row=r, column=col_e1[a]).value if a in col_e1 else None
            v2 = ws.cell(row=r, column=col_e2[a]).value if a in col_e2 else None

            v1c = clamp_rubrik(v1)
            v2c = clamp_rubrik(v2)

            if a in col_e1:
                ws.cell(row=r, column=col_e1[a], value=v1c)
            if a in col_e2:
                ws.cell(row=r, column=col_e2[a], value=v2c)

            if isinstance(v1c, (int, float)):
                vals_e1.append(v1c)
            if isinstance(v2c, (int, float)):
                vals_e2.append(v2c)

            if isinstance(v1c, (int, float)) and isinstance(v2c, (int, float)):
                avg = round((v1c + v2c) / 2, 2)
            elif isinstance(v1c, (int, float)):
                avg = v1c
            elif isinstance(v2c, (int, float)):
                avg = v2c
            else:
                avg = None
            ws.cell(row=r, column=c_new[f"{a}_avg"], value=avg)
            if avg is not None:
                vals_avg.append(avg)

        rata_e1 = round(sum(vals_e1) / len(vals_e1), 2) if vals_e1 else None
        rata_e2 = round(sum(vals_e2) / len(vals_e2), 2) if vals_e2 else None
        rata_gab = round(sum(vals_avg) / len(vals_avg), 2) if vals_avg else None

        ws.cell(row=r, column=c_new["skor_rata_E1"], value=rata_e1)
        ws.cell(row=r, column=c_new["skor_rata_E2"], value=rata_e2)
        ws.cell(row=r, column=c_new["skor_rata_gabungan"], value=rata_gab)
        ws.cell(row=r, column=c_new["skor_total_7aspek"], value=rata_gab)

    # 4. Buat sheet perbandingan_llm_vs_manusia
    if "perbandingan_llm_vs_manusia" in wb.sheetnames:
        del wb["perbandingan_llm_vs_manusia"]
    ws_cmp = wb.create_sheet("perbandingan_llm_vs_manusia")

    cmp_headers = [
        "repo_name", "ecosystem",
        "rata_manusia", "rata_claude", "rata_qwen", "rata_deepseek",
        "gap_claude_vs_manusia", "gap_qwen_vs_manusia", "gap_deepseek_vs_manusia",
        "akurasi_manusia_%", "akurasi_claude_%", "akurasi_qwen_%", "akurasi_deepseek_%",
    ]
    ws_cmp.append(cmp_headers)
    for c in range(1, len(cmp_headers) + 1):
        cell = ws_cmp.cell(row=1, column=c)
        cell.fill = PatternFill("solid", fgColor="4472C4")
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", wrap_text=True)

    # Kumpulkan rata-rata per (repo, model)
    data_map = {}
    for r in range(2, ws.max_row + 1):
        repo = str(ws.cell(row=r, column=col_repo).value).strip()
        eco = str(ws.cell(row=r, column=col_eco).value).strip()
        model = str(ws.cell(row=r, column=col_model).value).strip().lower()
        if not repo or not model:
            continue
        val = ws.cell(row=r, column=c_new["skor_rata_gabungan"]).value
        data_map.setdefault(repo, {"ecosystem": eco})[model] = val

    # Ambil akurasi faktual dari sheet akurasi_faktual jika ada
    akurasi_map = {}
    if "akurasi_faktual" in wb.sheetnames:
        ws_ak = wb["akurasi_faktual"]
        h_ak = [ws_ak.cell(row=1, column=c).value for c in range(1, ws_ak.max_column + 1)]
        if all(x in h_ak for x in ["repo_name", "model_type", "status"]):
            i_repo = h_ak.index("repo_name") + 1
            i_model = h_ak.index("model_type") + 1
            i_status = h_ak.index("status") + 1
            agg = {}
            for r in range(2, ws_ak.max_row + 1):
                repo = str(ws_ak.cell(row=r, column=i_repo).value or "").strip()
                model = str(ws_ak.cell(row=r, column=i_model).value or "").strip().lower()
                status = str(ws_ak.cell(row=r, column=i_status).value or "").strip()
                if not repo or not model:
                    continue
                agg.setdefault((repo, model), {"Benar": 0, "Sebagian benar": 0, "Salah / tidak didukung": 0})
                if status == "Benar":
                    agg[(repo, model)]["Benar"] += 1
                elif status == "Sebagian benar":
                    agg[(repo, model)]["Sebagian benar"] += 1
                elif status == "Salah / tidak didukung":
                    agg[(repo, model)]["Salah / tidak didukung"] += 1
            for (repo, model), d in agg.items():
                denom = d["Benar"] + d["Sebagian benar"] + d["Salah / tidak didukung"]
                if denom > 0:
                    pct = round(((d["Benar"] * 1 + d["Sebagian benar"] * 0.5) / denom) * 100, 2)
                else:
                    pct = None
                akurasi_map[(repo, model)] = pct

    # Urutkan berdasarkan REPOS
    ordered_repos = [r["name"] for r in REPOS if r["name"] in data_map]
    for repo in ordered_repos:
        d = data_map[repo]
        eco = d.get("ecosystem", "")
        m_val = d.get("manusia")
        c_val = d.get("claude")
        q_val = d.get("qwen")
        ds_val = d.get("deepseek")

        def gap(x, base):
            if isinstance(x, (int, float)) and isinstance(base, (int, float)):
                return round(x - base, 2)
            return None

        ws_cmp.append([
            repo, eco,
            m_val, c_val, q_val, ds_val,
            gap(c_val, m_val), gap(q_val, m_val), gap(ds_val, m_val),
            akurasi_map.get((repo, "manusia")),
            akurasi_map.get((repo, "claude")),
            akurasi_map.get((repo, "qwen")),
            akurasi_map.get((repo, "deepseek")),
        ])

    # Styling lebar kolom
    widths_cmp = [22, 10, 14, 14, 14, 14, 18, 18, 18, 18, 18, 18, 18]
    for i, w in enumerate(widths_cmp, 1):
        ws_cmp.column_dimensions[get_column_letter(i)].width = w

    for i in range(5, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(i)].width = max(12, len(str(headers[i-1])) + 2)

    wb.save(XLSX)
    print("SELESAI. File disimpan:", XLSX)
    print("Sheet checklist_komponen dihapus (jika ada).")
    print("Sheet perbandingan_llm_vs_manusia dibuat.")

if __name__ == "__main__":
    main()