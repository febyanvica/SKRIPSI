# run_05_statistics.py
"""
Menjalankan uji Friedman (perbandingan 4 kondisi README: manusia, claude, qwen, deepseek)
dan Kruskal-Wallis (perbandingan 3 ekosistem: PyPI, NPM, Go).
Input: hasil_penelitian.xlsx sheet 'ringkasan' (kolom skor_total_manusia).
Jalankan setelah sheet ringkasan terisi.
Output: dicetak ke layar + ditambahkan sebagai sheet 'hasil_statistik'.
"""
import numpy as np
from openpyxl import load_workbook
from scipy.stats import friedmanchisquare, kruskal

from config import REPOS, MODELS, EXCEL_FILE


def load_ringkasan():
    wb = load_workbook(EXCEL_FILE)
    ws = wb["ringkasan"]
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    rows = []
    for r in range(2, ws.max_row + 1):
        data = {}
        for c, h in enumerate(headers, 1):
            data[h] = ws.cell(row=r, column=c).value
        if data.get("repo_name"):
            rows.append(data)
    return wb, ws, rows


def main():
    print("=" * 70)
    print("LANGKAH 5: UJI STATISTIK (Friedman & Kruskal-Wallis)")
    print("=" * 70)

    wb, ws_ring, rows = load_ringkasan()

    # Kelompokkan skor_total per repo per model
    by_repo = {}
    for r in rows:
        if r.get("skor_total_manusia") is None:
            continue
        by_repo.setdefault(r["repo_name"], {})[r["model_type"]] = r["skor_total_manusia"]

    # ---- Uji Friedman ----
    friedman_res = None
    complete_repos = [repo for repo, d in by_repo.items()
                      if all(m in d and d[m] is not None for m in ["manusia"] + MODELS)]
    if len(complete_repos) >= 2:
        groups = {k: [] for k in ["manusia"] + MODELS}
        for repo in complete_repos:
            for k in groups:
                groups[k].append(by_repo[repo][k])
        print(f"\nUji Friedman (n={len(complete_repos)} repositori yang lengkap)")
        try:
            stat, p = friedmanchisquare(*[groups[k] for k in ["manusia"] + MODELS])
            print(f"  chi-square = {stat:.4f}")
            print(f"  p-value    = {p:.4f}")
            print(f"  Kesimpulan : {'Ada perbedaan signifikan' if p < 0.05 else 'Tidak ada perbedaan signifikan'} (alpha=0.05)")
            friedman_res = {"n": len(complete_repos), "stat": stat, "p": p}
        except Exception as e:
            print(f"  ERROR: {e}")
    else:
        print("\nUji Friedman dilewati: data skor_total belum lengkap.")

    # ---- Uji Kruskal-Wallis per model ----
    print("\nUji Kruskal-Wallis per model (perbandingan ekosistem)")
    kruskal_res = []
    for model in ["manusia"] + MODELS:
        groups = {"PyPI": [], "NPM": [], "Go": []}
        for r in rows:
            if r.get("model_type") != model:
                continue
            if r.get("skor_total_manusia") is None:
                continue
            eco = r.get("ecosystem")
            if eco in groups:
                groups[eco].append(r["skor_total_manusia"])
        # Butuh minimal 2 grup berisi
        non_empty = [g for g in groups.values() if len(g) > 0]
        if len(non_empty) < 2:
            print(f"  {model}: data ekosistem belum lengkap, dilewati.")
            continue
        try:
            stat, p = kruskal(*non_empty)
            print(f"  {model:10s} -> H = {stat:.4f}, p = {p:.4f} "
                  f"({'signifikan' if p < 0.05 else 'tidak signifikan'})")
            kruskal_res.append({"model": model, "H": stat, "p": p,
                                "n_PyPI": len(groups['PyPI']),
                                "n_NPM": len(groups['NPM']),
                                "n_Go": len(groups['Go'])})
        except Exception as e:
            print(f"  {model}: ERROR {e}")

    # ---- Tulis hasil ke sheet baru ----
    if "hasil_statistik" in wb.sheetnames:
        del wb["hasil_statistik"]
    ws = wb.create_sheet("hasil_statistik")
    ws.append(["Jenis Uji", "Detail", "Nilai", "p-value", "Kesimpulan"])
    ws["A1"].font = ws["B1"].font = ws["C1"].font = ws["D1"].font = ws["E1"].font = \
        type(ws["A1"].font)(bold=True, color="FFFFFF")
    from openpyxl.styles import PatternFill
    for c in range(1, 6):
        ws.cell(row=1, column=c).fill = PatternFill("solid", fgColor="4472C4")

    if friedman_res:
        ws.append(["Friedman (4 kondisi README)",
                   f"n={friedman_res['n']} repositori",
                   round(friedman_res["stat"], 4),
                   round(friedman_res["p"], 4),
                   "Ada perbedaan" if friedman_res["p"] < 0.05 else "Tidak ada perbedaan"])
    for kr in kruskal_res:
        ws.append([f"Kruskal-Wallis ({kr['model']})",
                   f"PyPI={kr['n_PyPI']}, NPM={kr['n_NPM']}, Go={kr['n_Go']}",
                   round(kr["H"], 4),
                   round(kr["p"], 4),
                   "Ada perbedaan" if kr["p"] < 0.05 else "Tidak ada perbedaan"])

    from openpyxl.utils import get_column_letter
    for i, w in enumerate([35, 30, 14, 14, 24], 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    wb.save(EXCEL_FILE)
    print(f"\nHasil statistik disimpan di sheet 'hasil_statistik' pada {EXCEL_FILE}")


if __name__ == "__main__":
    main()