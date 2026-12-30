# sinkronisasi_akurasi.py
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font

from config import EXCEL_FILE

def hitung_akurasi_dan_cakupan(wb):
    ws = wb["akurasi_faktual"]
    h = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    ir = h.index("repo_name") + 1
    im = h.index("model_type") + 1
    ist = h.index("status") + 1

    agg = {}
    for r in range(2, ws.max_row + 1):
        repo = str(ws.cell(row=r, column=ir).value or "").strip()
        model = str(ws.cell(row=r, column=im).value or "").strip().lower()
        st = str(ws.cell(row=r, column=ist).value or "").strip()
        if not repo or not model:
            continue
        d = agg.setdefault((repo, model), {"benar": 0, "salah": 0, "tidak": 0, "total": 0})
        d["total"] += 1
        if st == "Benar":
            d["benar"] += 1
        elif st in ("Salah / tidak didukung", "Salah"):
            d["salah"] += 1
        else:
            d["tidak"] += 1

    akurasi_map = {}
    cakupan_map = {}
    for k, d in agg.items():
        denom = d["benar"] + d["salah"]
        akurasi_map[k] = round(d["benar"] / denom * 100, 2) if denom > 0 else None
        cakupan_map[k] = round((d["benar"] + d["salah"]) / d["total"] * 100, 2) if d["total"] > 0 else 0
    return akurasi_map, cakupan_map

def main():
    wb = load_workbook(EXCEL_FILE)
    akurasi_map, cakupan_map = hitung_akurasi_dan_cakupan(wb)

    # 1. ringkasan
    if "ringkasan" in wb.sheetnames:
        ws = wb["ringkasan"]
        h = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
        for name in ["akurasi_faktual_persen", "cakupan_verifikasi_persen"]:
            if name not in h:
                c = ws.max_column + 1
                ws.cell(row=1, column=c, value=name)
                ws.cell(row=1, column=c).fill = PatternFill("solid", fgColor="4472C4")
                ws.cell(row=1, column=c).font = Font(color="FFFFFF", bold=True)
                h.append(name)
        ir = h.index("repo_name") + 1
        im = h.index("model_type") + 1
        iak = h.index("akurasi_faktual_persen") + 1
        icov = h.index("cakupan_verifikasi_persen") + 1
        for r in range(2, ws.max_row + 1):
            repo = str(ws.cell(row=r, column=ir).value or "").strip()
            model = str(ws.cell(row=r, column=im).value or "").strip().lower()
            if not repo or not model:
                continue
            ws.cell(row=r, column=iak, value=akurasi_map.get((repo, model)))
            ws.cell(row=r, column=icov, value=cakupan_map.get((repo, model)))
        print("[RINGKASAN] akurasi_faktual_persen & cakupan_verifikasi_persen diperbarui")

    # 2. perbandingan_llm_vs_manusia
    if "perbandingan_llm_vs_manusia" in wb.sheetnames:
        ws = wb["perbandingan_llm_vs_manusia"]
        h = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
        ir = h.index("repo_name") + 1

        # Tentukan kolom target; tambahkan kolom cakupan di sebelah akurasi masing-masing
        targets = [
            ("manusia",  "akurasi_manusia_%",  "cakupan_manusia_%"),
            ("claude",   "akurasi_claude_%",   "cakupan_claude_%"),
            ("qwen",     "akurasi_qwen_%",     "cakupan_qwen_%"),
            ("deepseek", "akurasi_deepseek_%", "cakupan_deepseek_%"),
        ]

        # Pastikan kolom cakupan ada (jika belum, tambahkan di paling kanan)
        for _, _, cov_name in targets:
            if cov_name not in h:
                c = ws.max_column + 1
                ws.cell(row=1, column=c, value=cov_name)
                ws.cell(row=1, column=c).fill = PatternFill("solid", fgColor="4472C4")
                ws.cell(row=1, column=c).font = Font(color="FFFFFF", bold=True)
                h.append(cov_name)

        # Untuk masing-masing baris, isi akurasi & cakupan
        for model, ak_col, cov_col in targets:
            if ak_col not in h:
                continue
            iak = h.index(ak_col) + 1
            icov = h.index(cov_col) + 1
            for r in range(2, ws.max_row + 1):
                repo = str(ws.cell(row=r, column=ir).value or "").strip()
                if not repo:
                    continue
                ws.cell(row=r, column=iak, value=akurasi_map.get((repo, model)))
                ws.cell(row=r, column=icov, value=cakupan_map.get((repo, model)))
        print("[PERBANDINGAN] akurasi_*_% & cakupan_*_% diperbarui")

    # 3. kategori_akurasi di penilaian_manusia
    if "penilaian_manusia" in wb.sheetnames:
        ws = wb["penilaian_manusia"]
        h = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
        if "kategori_akurasi" not in h:
            c = ws.max_column + 1
            ws.cell(row=1, column=c, value="kategori_akurasi")
            ws.cell(row=1, column=c).fill = PatternFill("solid", fgColor="4472C4")
            ws.cell(row=1, column=c).font = Font(color="FFFFFF", bold=True)
            h.append("kategori_akurasi")
        ikat = h.index("kategori_akurasi") + 1
        ir = h.index("repo_name") + 1
        im = h.index("model_type") + 1
        for r in range(2, ws.max_row + 1):
            repo = str(ws.cell(row=r, column=ir).value or "").strip()
            model = str(ws.cell(row=r, column=im).value or "").strip().lower()
            a = akurasi_map.get((repo, model))
            if a is None:
                lab = "N/A"
            elif a >= 90:
                lab = "Tinggi"
            elif a >= 75:
                lab = "Sedang"
            else:
                lab = "Rendah"
            ws.cell(row=r, column=ikat, value=lab)
        print("[PENILAIAN_MANUSIA] kategori_akurasi diisi")

    wb.save(EXCEL_FILE)
    print("SELESAI. File disimpan:", EXCEL_FILE)

if __name__ == "__main__":
    main()