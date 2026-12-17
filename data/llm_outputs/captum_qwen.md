# Captum

[![Python](https://img.shields.io/badge/Python-%3E%3D3.10-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-BSD%203--Clause-green.svg)](https://opensource.org/licenses/BSD-3-Clause)
[![PyPI](https://img.shields.io/badge/PyPI-captum-orange.svg)](https://pypi.org/project/captum/)

Captum (berarti "pemahaman" dalam bahasa Latin) adalah pustaka interpretabilitas dan pemahaman model yang serbaguna dan terbuka untuk PyTorch. Pustaka ini berisi implementasi tujuan umum dari algoritma seperti *integrated gradients*, *saliency maps*, *smoothgrad*, *vargrad*, dan lainnya untuk model PyTorch. Captum juga memiliki integrasi cepat untuk model yang dibangun dengan pustaka khusus domain seperti `torchvision`, `torchtext`, dan lainnya.

## Fitur Utama

- **Multi-Modal**: Mendukung interpretabilitas model di berbagai modalitas, termasuk visi (vision), teks, dan lainnya.
- **Dibangun di atas PyTorch**: Mendukung sebagian besar jenis model PyTorch dan dapat digunakan dengan modifikasi minimal pada jaringan saraf asli.
- **Dapat Diperluas (Extensible)**: Pustaka *open source* dan generik untuk penelitian interpretabilitas. Memudahkan implementasi dan pembandingan (*benchmark*) algoritma baru.

## Prasyarat

- **Python**: `>=3.10`
- **Dependensi Inti**:
  - `torch >= 2.3`
  - `matplotlib`
  - `numpy`
  - `packaging`
  - `tqdm`
  - `typing_extensions >= 4.4`

## Instalasi

### Instalasi Standar
Via Conda (direkomendasikan):
```bash
conda install captum -c pytorch
```

Via Pip:
```bash
pip install captum
```

### Instalasi untuk Pengembangan
Jika Anda ingin berkontribusi atau menjalankan pengujian lokal:
```bash
git clone https://github.com/pytorch/captum.git
cd captum
pip install -e .[dev]
```

## Cara Penggunaan (Quick Start)

Berikut adalah contoh dasar penggunaan algoritma *Integrated Gradients* pada model PyTorch sederhana:

```python
import numpy as np
import torch
import torch.nn as nn
from captum.attr import IntegratedGradients

class ToyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.lin1 = nn.Linear(3, 3)
        self.relu = nn.ReLU()
        self.lin2 = nn.Linear(3, 2)
        # initialize weights and biases
        self.lin1.weight = nn.Parameter(torch.arange(-4.0, 5.0).view(3, 3))
        self.lin1.bias = nn.Parameter(torch.zeros(1, 3))
        self.lin2.weight = nn.Parameter(torch.arange(-3.0, 3.0).view(2, 3))
        self.lin2.bias = nn.Parameter(torch.ones(1, 2))

    def forward(self, input):
        return self.lin2(self.relu(self.lin1(input)))

model = ToyModel()
model.eval()

# Membuat komputasi menjadi deterministik
torch.manual_seed(123)
np.random.seed(123)

# Mendefinisikan tensor input dan baseline
input = torch.rand(2, 3)
baseline = torch.zeros(2, 3)

# Memilih algoritma, membuat instansiasi, dan menerapkannya
ig = IntegratedGradients(model)
attributions, delta = ig.attribute(input, baseline, target=0, return_convergence_delta=True)

print('IG Attributions:', attributions)
print('Convergence Delta:', delta)
```

**Output yang diharapkan:**
```text
IG Attributions: tensor([[-0.5922, -1.5497, -1.0067],
                         [ 0.0000, -0.2219, -5.1991]])
Convergence Delta: tensor([2.3842e-07, -4.7684e-07])
```

## Arsitektur Repositori

Struktur folder utama mencerminkan modularitas pustaka:

- `captum/attr`: Implementasi algoritma atribusi fitur, neuron, dan lapisan (misalnya, `IntegratedGradients`, `DeepLift`, `LRP`, `Lime`, `ShapleyValues`).
- `captum/concept`: Interpretabilitas berbasis konsep (misalnya, `TCAV`).
- `captum/influence`: Identifikasi contoh data yang berpengaruh (misalnya, `TracInCP`).
- `captum/robust`: Alat untuk mengevaluasi ketahanan model (misalnya, `FGSM`, `PGD`, `AttackComparator`).
- `captum/metrics`: Metrik untuk mengevaluasi hasil interpretabilitas.
- `captum/module`: Implementasi *stochastic gates* (misalnya, `binary_concrete_stochastic_gates`, `gaussian_stochastic_gates`).
- `captum/_utils`: Utilitas internal (penanganan gradien, *typing*, *progress bar*).
- `tutorials/`: Kumpulan tutorial Jupyter Notebook yang mencakup berbagai kasus penggunaan (BERT, CIFAR, Llama2, Deteksi Objek, dll.).
- `website/` & `sphinx/`: Sumber kode untuk dokumentasi situs web (Docusaurus) dan referensi API (Sphinx).

## Panduan Kontribusi

Kami menyambut kontribusi dari komunitas. Berikut adalah ringkasan proses pengembangan:

1. **Diskusi**: Buat atau temukan *issue* di [GitHub Issues](https://github.com/pytorch/captum/issues) sebelum memulai pengerjaan. Untuk perubahan API atau algoritma baru, dokumen desain mungkin akan diminta.
2. **Kloning & Instalasi**:
   ```bash
   git clone https://github.com/pytorch/captum.git
   cd captum
   pip install -e .[dev]
   ```
3. **Gaya Kode**: Kami menggunakan `ufmt` dan `flake8`. Pastikan kode Anda diformat dengan:
   ```bash
   ufmt format .
   flake8 .
   ```
4. **Pemeriksaan Tipe**: Captum menggunakan *type hints* Python 3.10+ dan diperiksa menggunakan `pyrefly`:
   ```bash
   pyrefly check captum --project-excludes='**/fb/**' --python-version=3.10 --permissive-ignores --untyped-def-behavior=check-and-infer-return-any
   ```
5. **Pengujian Unit**: Jalankan suite pengujian menggunakan `pytest`:
   ```bash
   pytest -ra
   ```
6. **Dokumentasi**: Bangun dokumentasi lokal menggunakan skrip yang disediakan:
   ```bash
   ./scripts/build_docs.sh
   ```

## Lisensi

Proyek ini dilisensikan di bawah **BSD 3-Clause License**. Lihat file `LICENSE` untuk detail lengkapnya.

## Penulis & Kontak

- **Penulis**: PyTorch Team
- **Situs Web & Dokumentasi**: [https://captum.ai](https://captum.ai)
- **Sumber Kode**: [https://github.com/pytorch/captum](https://github.com/pytorch/captum)
- **Paket Conda**: [https://anaconda.org/pytorch/captum](https://anaconda.org/pytorch/captum)

## Kutipan (Citation)

Jika Anda menggunakan Captum dalam penelitian Anda, silakan kutip makalah berikut:

```bibtex
@misc{kokhlikyan2020captum,
  title={Captum: A unified and generic model interpretability library for PyTorch},
  author={Narine Kokhlikyan and Vivek Miglani and Miguel Martin and Edward Wang and Bilal Alsallakh and Jonathan Reynolds and Alexander Melnikov and Natalia Kliushkina and Carlos Araya and Siqi Yan and Orion Reblitz-Richardson},
  year={2020},
  eprint={2009.07896},
  archivePrefix={arXiv},
  primaryClass={cs.LG}
}
```