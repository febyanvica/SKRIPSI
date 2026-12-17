import shutil
from config import REPOS, REPOS_DIR, HUMAN_READMES_DIR

print("Mulai menyalin README manusia...")
print("-" * 50)

berhasil = 0
gagal = 0

for repo in REPOS:
    repo_name = repo["name"]
    folder_repo = REPOS_DIR / repo["local_path"]
    
    # Cek apakah folder repo ada
    if not folder_repo.exists():
        print(f"[GAGAL] Folder untuk {repo_name} tidak ditemukan di {folder_repo}")
        gagal += 1
        continue

    # Cari file README dengan berbagai kemungkinan nama
    src_file = None
    for candidate in ["README.md", "readme.md", "Readme.md", "README.rst", "README.txt", "README"]:
        p = folder_repo / candidate
        if p.exists():
            src_file = p
            break
            
    if src_file:
        # Tentukan tujuan simpan
        dst_file = HUMAN_READMES_DIR / f"{repo_name}_human.md"
        
        # Salin file
        shutil.copy(src_file, dst_file)
        print(f"[BERHASIL] {repo_name} -> {dst_file.name}")
        berhasil += 1
    else:
        print(f"[GAGAL] README tidak ditemukan di dalam folder {repo_name}")
        gagal += 1

print("-" * 50)
print(f"Selesai! Berhasil: {berhasil}, Gagal: {gagal}")