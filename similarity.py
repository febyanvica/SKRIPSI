# run_bert_cosine.py
"""
Menghitung BERTScore (F1) dan Cosine Similarity (TF-IDF)
antara README manusia (referensi) dan README LLM (kandidat).
Hasil ditulis ke sheet 'ringkasan' di hasil_penelitian.xlsx.
"""
import re
from pathlib import Path
from openpyxl import load_workbook
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import REPOS, MODELS, EXCEL_FILE, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR

try:
    from bert_score import score as bert_score_fn
    BERT_AVAILABLE = True
except ImportError:
    BERT_AVAILABLE = False
    print("[PERINGATAN] bert-score belum terinstal.")
    print("Install: pip install bert-score")

def read_md(path: Path):
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else None

def clean_text(text: str) -> str:
    text = re.sub(r'[#*`>_~\-]{1,}', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def main():
    print("=" * 70)
    print("MENGHITUNG BERTScore & COSINE SIMILARITY")
    print("=" * 70)

    pairs = []
    for repo in REPOS:
        human = read_md(HUMAN_READMES_DIR / f"{repo['name']}_human.md")
        if not human:
            print(f"[SKIP] {repo['name']}: human README tidak ada")
            continue
        for model in MODELS:
            llm = read_md(LLM_OUTPUTS_DIR / f"{repo['name']}_{model}.md")
            if not llm:
                print(f"[SKIP] {repo['name']} / {model}: output LLM tidak ada")
                continue
            pairs.append({
                "repo": repo["name"],
                "ecosystem": repo["ecosystem"],
                "model": model,
                "human": human,
                "llm": llm,
            })

    print(f"Total pasangan siap dihitung: {len(pairs)}")
    if not pairs:
        print("Tidak ada data. Pastikan folder human_readmes dan llm_outputs terisi.")
        return

    # ===== COSINE SIMILARITY (TF-IDF) =====
    print("\n[1/2] Menghitung Cosine Similarity (TF-IDF)...")
    all_texts = []
    for p in pairs:
        all_texts.append(clean_text(p["human"]))
        all_texts.append(clean_text(p["llm"]))
    vectorizer = TfidfVectorizer(max_features=5000)
    vectorizer.fit(all_texts)

    cos_scores = {}
    for p in pairs:
        v_h = vectorizer.transform([clean_text(p["human"])])
        v_l = vectorizer.transform([clean_text(p["llm"])])
        sim = cosine_similarity(v_h, v_l)[0][0]
        cos_scores[(p["repo"], p["model"])] = float(sim)

    # ===== BERTScore =====
    bert_scores = {}
    if BERT_AVAILABLE:
        print("[2/2] Menghitung BERTScore (bisa beberapa menit)...")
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
            for i, p in enumerate(pairs):
                key = (p["repo"], p["model"])
                bert_scores[key] = {
                    "P": float(P[i]),
                    "R": float(R[i]),
                    "F1": float(F1[i]),
                }
        except Exception as e:
            print(f"[ERROR BERTScore] {e}")
            print("Skor BERTScore akan dikosongkan, Cosine tetap tersedia.")
    else:
        print("BERTScore dilewati (library belum ada).")

    # ===== TULIS KE EXCEL =====
    print("\nMenulis hasil ke Excel...")
    wb = load_workbook(EXCEL_FILE)
    ws = wb["ringkasan"]
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]

    # cari atau buat kolom
    def get_or_create_col(name):
        if name in headers:
            return headers.index(name) + 1
        new_c = ws.max_column + 1
        ws.cell(row=1, column=new_c, value=name)
        headers.append(name)
        return new_c

    col_repo = get_or_create_col("repo_name")
    col_model = get_or_create_col("model_type")
    col_bert = get_or_create_col("bertscore_f1")
    col_cos = get_or_create_col("cosine_similarity")

    # Tulis
    for r in range(2, ws.max_row + 1):
        repo = str(ws.cell(row=r, column=col_repo).value or "").strip()
        model = str(ws.cell(row=r, column=col_model).value or "").strip().lower()
        if not repo or not model:
            continue
        if model == "manusia":
            continue
        key = (repo, model)
        if key in cos_scores:
            ws.cell(row=r, column=col_cos, value=round(cos_scores[key], 4))
        if key in bert_scores:
            ws.cell(row=r, column=col_bert, value=round(bert_scores[key]["F1"], 4))

    wb.save(EXCEL_FILE)
    print(f"SELESAI. Hasil disimpan di {EXCEL_FILE} sheet 'ringkasan'.")
    print("Cek kolom bertscore_f1 dan cosine_similarity.")

if __name__ == "__main__":
    main()