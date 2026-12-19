# cek_kosong.py
from openpyxl import load_workbook
from config import EXCEL_FILE

wb = load_workbook(EXCEL_FILE)
ws = wb["penilaian_manusia"]
headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]

col_ak = headers.index("akurasi_E1") + 1
col_kg = headers.index("kegunaan_E1") + 1

kosong_ak = kosong_kg = 0
for r in range(2, ws.max_row + 1):
    if ws.cell(row=r, column=col_ak).value in (None, ""):
        kosong_ak += 1
    if ws.cell(row=r, column=col_kg).value in (None, ""):
        kosong_kg += 1

print(f"Total baris data: {ws.max_row - 1}")
print(f"akurasi_E1 kosong: {kosong_ak}")
print(f"kegunaan_E1 kosong: {kosong_kg}")