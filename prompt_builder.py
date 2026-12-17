# prompt_builder.py

def _format_metadata(metadata: dict) -> str:
    if not metadata:
        return "(Tidak ada file metadata yang ditemukan)"
    parts = []
    for fname, content in metadata.items():
        parts.append(f"\n### {fname}\n```\n{content}\n```\n")
    return "\n".join(parts)


def build_prompt(context: dict, repo_name: str) -> str:
    ecosystem = context["ecosystem"]
    folder_tree = context["folder_tree"]
    source_code = context["source_code"]
    metadata_str = _format_metadata(context["metadata"])

    prompt = f"""Anda adalah seorang technical writer ahli. Tugas Anda adalah menulis file README.md untuk sebuah repositori perangkat lunak open source.

ATURAN KETAT:
1. Anda HANYA boleh menggunakan informasi dari kode sumber, struktur folder, dan metadata paket yang disediakan di bawah.
2. JANGAN mengarang fitur, perintah, nama dependensi, versi, atau API yang tidak muncul dalam materi yang diberikan.
3. Jika suatu informasi tidak dapat dipastikan dari materi, lewati atau tulis "Tidak dapat dipastikan dari kode sumber".
4. Output HARUS berupa Markdown murni, siap disimpan sebagai README.md.
5. Jangan menambahkan komentar meta seperti "berikut adalah README..." — langsung mulai dengan judul `#`.

KONTEKS REPOSITORI:
- Nama repositori: {repo_name}
- Ekosistem: {ecosystem}

STRUKTUR FOLDER:
{folder_tree}

METADATA PAKET (jika ada):
{metadata_str}

KODE SUMBER:
{source_code}

INSTRUKSI:
Hasilkan file README.md lengkap yang mencakup komponen berikut (jika dapat dipastikan dari materi yang diberikan):
1. Deskripsi proyek (tujuan, fitur utama)
2. Instalasi (perintah, prasyarat)
3. Cara penggunaan (contoh kode, perintah CLI)
4. Fitur utama (daftar)
5. Prasyarat (versi runtime, sistem)
6. Panduan kontribusi (jika ada petunjuk dalam kode)
7. Lisensi (jika terlihat dari file LICENSE atau metadata)
8. Kontak / penulis (jika tercatat dalam metadata)
9. Badges (jika sesuai)
10. Metadata paket (nama, versi, dependensi)
11. Arsitektur (jika struktur folder dapat mencerminkan hal ini)

Jika suatu komponen tidak dapat dipastikan dari materi yang diberikan, lewati atau tandai dengan jelas.
"""
    return prompt
