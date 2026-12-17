# run_01_generate_prompts.py
"""
Menghasilkan file prompt untuk setiap repo.
Setelah dijalankan, buka setiap file di data/prompts/,
salin isinya ke Claude/Qwen/DeepSeek, lalu simpan README yang dihasilkan
ke data/llm_outputs/{repo_name}_{model}.md
"""
from config import REPOS, REPOS_DIR, PROMPTS_DIR
from repo_context_builder import build_repo_context
from prompt_builder import build_prompt


def main():
    print("=" * 70)
    print("LANGKAH 1: GENERATE PROMPTS")
    print("=" * 70)
    total = len(REPOS)
    for idx, repo in enumerate(REPOS, 1):
        name = repo["name"]
        ecosystem = repo["ecosystem"]
        local = repo["local_path"]
        repo_path = REPOS_DIR / local

        if not repo_path.exists():
            print(f"[{idx}/{total}] SKIP {name}: folder tidak ditemukan ({repo_path})")
            continue

        print(f"[{idx}/{total}] Memproses: {name} ({ecosystem})")
        try:
            ctx = build_repo_context(repo_path, ecosystem)
        except Exception as e:
            print(f"   ERROR: {e}")
            continue

        prompt = build_prompt(ctx, name)
        out = PROMPTS_DIR / f"{name}_prompt.txt"
        with open(out, 'w', encoding='utf-8') as f:
            f.write(prompt)

        print(f"   -> {out.name}")
        print(f"   -> kode sumber: {ctx['total_source_chars']} karakter, prompt total: {len(prompt)} karakter")

    print("\nSELESAI. Selanjutnya:")
    print("1. Buka setiap file di data/prompts/")
    print("2. Copy seluruh isinya, tempel ke Claude (chat baru), lalu copy README yang dihasilkan")
    print("3. Simpan ke data/llm_outputs/{repo}_{model}.md  (contoh: requests_claude.md)")
    print("4. Ulangi untuk Qwen dan DeepSeek")


if __name__ == "__main__":
    main()