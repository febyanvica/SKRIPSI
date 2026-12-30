# statistics_7aspek.py
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from scipy.stats import friedmanchisquare, kruskal
from config import REPOS, MODELS, EXCEL_FILE

KOLOM_DIUJI = ["skor_rata_gabungan", "persen_akurasi_faktual"]

def main():
    wb = load_workbook(EXCEL_FILE)
    ws = wb["penilaian_manusia"]
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]

    col_repo = headers.index("repo_name") + 1
    col_eco = headers.index("ecosystem") + 1
    col_model = headers.index("model_type") + 1

    # Pastikan ada kolom skor_rata_gabungan
    if "skor_rata_gabungan" not in headers:
        raise ValueError("Kolom skor_rata_gabungan belum ada. Jalankan sync_dan_hitung_penilaian.py dulu.")

    col_skor = headers.index("skor_rata_gabungan") + 1

    if "hasil_statistik" in wb.sheetnames:
        del wb["hasil_statistik"]
    ws_out = wb.create_sheet("hasil_statistik")
    ws_out.append(["Kolom Diuji", "Jenis Uji", "Detail", "Nilai", "p-value", "Kesimpulan"])
    for c in range(1, 7):
        ws_out.cell(row=1, column=c).fill = PatternFill("solid", fgColor="4472C4")
        ws_out.cell(row=1, column=c).font = ws_out.cell(row=1, column=c).font.copy(bold=True, color="FFFFFF")

    for kolom in KOLOM_DIUJI:
        if kolom not in headers:
            print(f"[SKIP] {kolom} tidak ada")
            continue
        col_val = headers.index(kolom) + 1
        print(f"\n=== Kolom: {kolom} ===")

        # Friedman
        by_repo = {}
        for r in range(2, ws.max_row + 1):
            repo = str(ws.cell(row=r, column=col_repo).value or "").strip()
            model = str(ws.cell(row=r, column=col_model).value or "").strip().lower()
            val = ws.cell(row=r, column=col_val).value
            if not repo or not model or val is None:
                continue
            by_repo.setdefault(repo, {})[model] = float(val)
        complete = [repo for repo, d in by_repo.items()
                    if all(m in d for m in ["manusia"] + MODELS)]
        if len(complete) >= 2:
            groups = {k: [by_repo[r][k] for r in complete] for k in ["manusia"] + MODELS}
            stat, p = friedmanchisquare(*[groups[k] for k in ["manusia"] + MODELS])
            concl = "Ada perbedaan" if p < 0.05 else "Tidak ada perbedaan"
            print(f"  Friedman (n={len(complete)}): chi2={stat:.4f}, p={p:.4f} -> {concl}")
            ws_out.append([kolom, "Friedman (4 kondisi)", f"n={len(complete)}",
                           round(stat, 4), round(p, 4), concl])
        else:
            print("  Friedman dilewati: data lengkap kurang")

        # Kruskal-Wallis per model
        for model in ["manusia"] + MODELS:
            groups = {"PyPI": [], "NPM": [], "Go": []}
            for r in range(2, ws.max_row + 1):
                if str(ws.cell(row=r, column=col_model).value or "").strip().lower() != model:
                    continue
                eco = str(ws.cell(row=r, column=col_eco).value or "").strip()
                val = ws.cell(row=r, column=col_val).value
                if val is None or eco not in groups:
                    continue
                groups[eco].append(float(val))
            non_empty = [g for g in groups.values() if len(g) > 0]
            if len(non_empty) < 2:
                continue
            stat, p = kruskal(*non_empty)
            concl = "Ada perbedaan" if p < 0.05 else "Tidak ada perbedaan"
            print(f"  KW ({model}): H={stat:.4f}, p={p:.4f} -> {concl}")
            ws_out.append([kolom, f"Kruskal-Wallis ({model})",
                           f"PyPI={len(groups['PyPI'])}, NPM={len(groups['NPM'])}, Go={len(groups['Go'])}",
                           round(stat, 4), round(p, 4), concl])

    wb.save(EXCEL_FILE)
    print("\nSelesai. Cek sheet 'hasil_statistik'.")

if __name__ == "__main__":
    main()