# run_04_semantic_similarity.py
"""
Menghitung BERTScore dan Cosine Similarity antara README LLM dengan README manusia.
Butuh: pip install bert-score sentence-transformers scikit-learn openpyxl
Jalankan setelah semua output LLM dan human README tersedia.
Hasil ditulis ke sheet 'ringkasan' di Excel (kolom bertscore_f1, cosine_similarity).
"""
import re
from openpyxl import load_workbook
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import REPOS, MODELS, EXCEL_FILE, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR

# Matikan BERTScore jika belum install (agar skrip tetap jalan untuk cosine saja)
try:
    from bert_score import score as bert_score_fn
    BERT_AVAILABLE = True
except ImportError:
    BERT_AVAILABLE = False
    print("[PERINGATAN] bert-score belum terinstal. Jalankan: pip install bert-score")
    print("             Skrip tetap jalan untuk Cosine Similarity saja.")


def clean_text(text: str) -> str:
    # Hapus markdown formatting sederhana dan whitespace berlebih
    text = re.sub(r'[#*`>_~\-]{1,}', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def read_md(path):
    if not path.exists():
        return None
    return path.read_text(encoding='utf-8', errors='ignore')


def main():
    print("=" * 70)
    print("LANGKAH 4: HITUNG BERTScore & COSINE SIMILARITY")
    print("=" * 70)

    # Siapkan daftar pasangan (repo, model) yang lengkap
    pairs = []
    for repo in REPOS:
        human = read_md(HUMAN_READMES_DIR / f"{repo['name']}_human.md")
        if not human:
            print(f"SKIP {repo['name']}: human README tidak ditemukan")
            continue
        for model in MODELS:
            llm = read_md(LLM_OUTPUTS_DIR / f"{repo['name']}_{model}.md")
            if not llm:
                print(f"SKIP {repo['name']} / {model}: output LLM tidak ditemukan")
                continue
            pairs.append({
                "repo": repo["name"],
                "ecosystem": repo["ecosystem"],
                "model": model,
                "human": human,
                "llm": llm,
            })

    if not pairs:
        print("Tidak ada pasangan data. Pastikan human_readmes/ dan llm_outputs/ terisi.")
        return

    print(f"Total pasangan: {len(pairs)}")

    # ---- Cosine Similarity (TF-IDF) ----
    print("\nMenghitung Cosine Similarity (TF-IDF)...")
    vectorizer = TfidfVectorizer(stop_words=None, max_features=5000)
    # Fit pada semua teks gabungan agar vektor berdimensi sama
    all_texts = []
    for p in pairs:
        all_texts.append(clean_text(p["human"]))
        all_texts.append(clean_text(p["llm"]))
    vectorizer.fit(all_texts)

    cos_scores = {}
    for p in pairs:
        v_h = vectorizer.transform([clean_text(p["human"])])
        v_l = vectorizer.transform([clean_text(p["llm"])])
        sim = cosine_similarity(v_h, v_l)[0][0]
        cos_scores[(p["repo"], p["model"])] = float(sim)

    # ---- BERTScore ----
    bert_scores = {}
    if BERT_AVAILABLE:
        print("Menghitung BERTScore (ini bisa memakan waktu beberapa menit)...")
        try:
            from tqdm import tqdm
            iterator = tqdm(pairs)
        except ImportError:
            iterator = pairs

        cands = [clean_text(p["llm"]) for p in pairs]
        refs = [clean_text(p["human"]) for p in pairs]
        try:
            P, R, F1 = bert_score_fn(
                cands, refs,
                lang="en",
                model_type="bert-base-uncased",
                verbose=False,
                batch_size=8,
            )
            for i, p in enumerate(iterator if iterator is not pairs else pairs):
                key = (pairs[i]["repo"], pairs[i]["model"])
                bert_scores[key] = {
                    "P": float(P[i]),
                    "R": float(R[i]),
                    "F1": float(F1[i]),
                }
        except Exception as e:
            print(f"[PERINGATAN] BERTScore gagal dijalankan: {e}")
            print("             Skor BERTScore akan dikosongkan.")
    else:
        print("BERTScore dilewati (tidak terinstal).")

    # ---- Tulis ke Excel ----
    print("\nMenulis hasil ke Excel...")
    wb = load_workbook(EXCEL_FILE)
    ws = wb["ringkasan"]
    # Cari header
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    try:
        col_bert = headers.index("bertscore_f1") + 1
        col_cos = headers.index("cosine_similarity") + 1
    except ValueError:
        print("Kolom bertscore_f1 / cosine_similarity tidak ditemukan di sheet 'ringkasan'.")
        return

    # Isi baris
    for row in range(2, ws.max_row + 1):
        repo = ws.cell(row=row, column=1).value
        model = ws.cell(row=row, column=3).value
        if repo is None or model is None:
            continue
        if model == "manusia":
            continue  # tidak dihitung
        key = (repo, model)
        if key in cos_scores:
            ws.cell(row=row, column=col_cos, value=round(cos_scores[key], 4))
        if key in bert_scores:
            ws.cell(row=row, column=col_bert,
                    value=round(bert_scores[key]["F1"], 4))

    wb.save(EXCEL_FILE)
    print(f"Selesai. Hasil disimpan di {EXCEL_FILE} (sheet 'ringkasan').")


if __name__ == "__main__":
    main()