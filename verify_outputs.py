# run_02_verify_outputs.py
"""
Memverifikasi bahwa 90 file output LLM sudah lengkap dan tidak kosong.
Jalankan setelah selesai menyalin semua README hasil LLM.
"""
from config import REPOS, MODELS, LLM_OUTPUTS_DIR


def main():
    print("=" * 70)
    print("LANGKAH 2: VERIFIKASI KELENGKAPAN OUTPUT LLM")
    print("=" * 70)
    missing = []
    too_small = []
    ok = 0
    for repo in REPOS:
        for model in MODELS:
            fpath = LLM_OUTPUTS_DIR / f"{repo['name']}_{model}.md"
            if not fpath.exists():
                missing.append(fpath.name)
            elif fpath.stat().st_size < 100:
                too_small.append(fpath.name)
            else:
                ok += 1

    print(f"Total file ditemukan dan OK: {ok} / {len(REPOS) * len(MODELS)}")
    if missing:
        print(f"\nFile HILANG ({len(missing)}):")
        for m in missing:
            print(f"   - {m}")
    if too_small:
        print(f"\nFile TERLALU KECIL (<100 bytes, kemungkinan kosong) ({len(too_small)}):")
        for m in too_small:
            print(f"   - {m}")
    if not missing and not too_small:
        print("\nSemua output LLM lengkap. Siap lanjut ke langkah berikutnya.")


if __name__ == "__main__":
    main()