# run_06_split_prompts.py
import re
from pathlib import Path
from config import REPOS, PROMPTS_DIR

# Tentukan batas karakter maksimal per bagian (aman untuk DeepSeek/LLM web)
MAX_CHARS_PER_CHUNK = 40000 

OUTPUT_DIR = PROMPTS_DIR / "split_prompts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def split_prompt_file(prompt_file):
    with open(prompt_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pisahkan berdasarkan penanda file: "--- File: nama_file ---"
    parts = re.split(r'(?=--- File: )', content)
    
    if len(parts) == 1:
        # Jika tidak ada penanda "--- File:", potong per 40.000 karakter saja
        chunks = [content[i:i+MAX_CHARS_PER_CHUNK] for i in range(0, len(content), MAX_CHARS_PER_CHUNK)]
    else:
        # Bagian pertama adalah instruksi awal (sebelum file kode dimulai)
        header = parts[0]
        file_blocks = parts[1:]

        chunks = []
        current_chunk = header
        
        for block in file_blocks:
            if len(current_chunk) + len(block) <= MAX_CHARS_PER_CHUNK:
                current_chunk += block
            else:
                chunks.append(current_chunk)
                current_chunk = "--- Lanjutan Kode Sumber ---\n\n" + block
        
        if current_chunk:
            chunks.append(current_chunk)

    return chunks

def main():
    print("=" * 70)
    print("MEMECAH PROMPT MENJADI BEBERAPA BAGIAN (MULTI-TURN)")
    print("=" * 70)
    print(f"Batas maksimal per bagian: {MAX_CHARS_PER_CHUNK} karakter\n")

    for repo in REPOS:
        repo_name = repo["name"]
        prompt_file = PROMPTS_DIR / f"{repo_name}_prompt.txt"
        
        if not prompt_file.exists():
            print(f"[SKIP] {repo_name}: file prompt tidak ditemukan.")
            continue

        chunks = split_prompt_file(prompt_file)
        total_parts = len(chunks)

        if total_parts > 1:
            print(f"[{repo_name}] Dipecah menjadi {total_parts} bagian.")
            for i, chunk in enumerate(chunks, 1):
                out_file = OUTPUT_DIR / f"{repo_name}_part{i}.txt"
                with open(out_file, 'w', encoding='utf-8') as f:
                    f.write(chunk)
                print(f"   -> {out_file.name} ({len(chunk)} karakter)")
        else:
            print(f"[{repo_name}] Tidak perlu dipecah (hanya 1 bagian).")
            
    print("\nSELESAI! File hasil pemecahan ada di folder: data/prompts/split_prompts/")

if __name__ == "__main__":
    main()