# Captum

[![PyPI](https://img.shields.io/pypi/v/captum)](https://pypi.org/project/captum/)
[![License: BSD-3-Clause](https://img.shields.io/badge/license-BSD--3--Clause-blue.svg)](LICENSE)

**Captum** adalah pustaka *Model Interpretability* untuk PyTorch. Captum berisi implementasi algoritma interpretabilitas dan pemahaman model yang bersifat umum, seperti Integrated Gradients, Saliency Maps, SmoothGrad, VarGrad, dan lainnya, serta dapat diintegrasikan dengan cepat pada model yang dibangun dengan pustaka domain-spesifik seperti torchvision dan torchtext.

- Situs web & dokumentasi: <https://captum.ai>
- Kode sumber: <https://github.com/pytorch/captum>
- Paket conda: <https://anaconda.org/pytorch/captum>

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Tutorial](#tutorial)
- [Dokumentasi](#dokumentasi)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Metadata Paket](#metadata-paket)
- [Sitasi](#sitasi)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)

## Fitur Utama

**Karakteristik pustaka**

- **Multi-modal** — mendukung interpretabilitas model lintas modalitas, termasuk visi (*vision*), teks, dan lainnya.
- **Dibangun di atas PyTorch** — mendukung sebagian besar tipe model PyTorch dan dapat digunakan dengan modifikasi minimal pada jaringan saraf asli.
- **Dapat diperluas (*extensible*)** — pustaka generik berlisensi terbuka untuk riset interpretabilitas; memudahkan implementasi dan *benchmark* algoritma baru.

**Algoritma dan komponen yang diekspor oleh `captum.attr`**

| Kategori | Kelas |
|---|---|
| Atribusi berbasis gradien | `IntegratedGradients`, `DeepLift`, `DeepLiftShap`, `GradientShap`, `InputXGradient`, `Saliency`, `GuidedBackprop`, `Deconvolution`, `GuidedGradCam`, `LRP`, `NoiseTunnel` |
| Atribusi berbasis perturbasi | `FeatureAblation`, `FeaturePermutation`, `Occlusion`, `ShapleyValueSampling`, `ShapleyValues`, `Lime`, `LimeBase`, `KernelShap`, `BaselineKernelShap`, `RandomBaselineKernelShap` |
| Atribusi layer | `LayerConductance`, `LayerActivation`, `InternalInfluence`, `LayerGradientXActivation`, `LayerGradCam`, `LayerDeepLift`, `LayerDeepLiftShap`, `LayerGradientShap`, `LayerIntegratedGradients`, `LayerFeatureAblation`, `LayerFeaturePermutation`, `LayerLRP` |
| Atribusi neuron | `NeuronGradient`, `NeuronIntegratedGradients`, `NeuronConductance`, `NeuronDeepLift`, `NeuronDeepLiftShap`, `NeuronGradientShap`, `NeuronGuidedBackprop`, `NeuronDeconvolution`, `NeuronFeatureAblation` |
| Atribusi LLM | `LLMAttribution`, `LLMGradientAttribution`, `LLMAttributionResult`, `RemoteLLMAttribution`, `RemoteLLMProvider`, `VLLMProvider` |
| Atribusi dataset | `DataLoaderAttribution` |
| *Interpretable input* | `InterpretableInput`, `TextTemplateInput`, `TextTokenInput`, `TextSegmentInput`, `ImageMaskInput` |
| Utilitas | `Summarizer`, `ClassSummarizer`, `visualization`, `configure_interpretable_embedding_layer`, `remove_interpretable_embedding_layer`, `TokenReferenceBase`, `ProductBaselines`, serta statistik (`Mean`, `StdDev`, `Var`, `Min`, `Max`, `Sum`, `Count`, `MSE`) |

**Paket lain di dalam `captum`**

- `captum.concept` — interpretabilitas berbasis konsep (tutorial TCAV tersedia di folder `tutorials`).
- `captum.influence` — contoh pengaruh (*influential examples*); tutorial TracInCP tersedia.
- `captum.metrics` — metrik evaluasi.
- `captum.robust` — serangan dan metrik ketahanan: `FGSM`, `PGD`, `AttackComparator`, `MinParamPerturbation`.
- `captum.module` — modul *stochastic gates* (`binary_concrete_stochastic_gates.py`, `gaussian_stochastic_gates.py`).
- `captum.log` — utilitas pencatatan (*logging*); pada paket sumber terbuka, `captum.log` menggunakan implementasi `dummy_log` yang tidak melakukan apa pun.

Paket ini menyertakan penanda tipe (`py.typed`) sehingga bersifat *typed*.

## Prasyarat

- Python `>= 3.10`
- PyTorch `>= 2.3`
- Dependensi inti: `matplotlib`, `numpy`, `packaging`, `torch>=2.3`, `tqdm`, `typing_extensions>=4.4`

Dependensi opsional (fungsionalitas tertentu; tidak diperlukan untuk fungsi inti): `openai`, `scikit-learn`, `annoy`.

Informasi mengenai sistem operasi yang didukung: Tidak dapat dipastikan dari kode sumber.

## Instalasi

Melalui conda (direkomendasikan):

```bash
conda install captum -c pytorch
```

Melalui pip:

```bash
pip install captum
```

Instalasi pengembangan (dengan seluruh dependensi untuk *linting*, pengujian, dan pembangunan dokumentasi):

```bash
git clone https://github.com/pytorch/captum.git
cd captum
pip install -e .[dev]
```

Ekstra opsional yang tersedia di `pyproject.toml`:

| Ekstra | Isi |
|---|---|
| `tutorials` | `torchtext`, `torchvision` |
| `test` | `pytest`, `pytest-cov`, `parameterized`, `black==26.10.1`, `flake8`, `pyrefly`, `usort==1.1.0`, `ufmt` |
| `optional` | `openai`, `scikit-learn`, `annoy` |
| `dev` | `captum[test,optional]`, `sphinx<8.2.0`, `sphinx-autodoc-typehints`, `sphinxcontrib-katex` |

## Cara Penggunaan

Berikut contoh memakai **Integrated Gradients** pada model sederhana.

**1. Buat dan siapkan model**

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
```

**2. Buat komputasi deterministik dengan menetapkan *random seed***

```python
torch.manual_seed(123)
np.random.seed(123)
```

**3. Definisikan *input* dan *baseline***

```python
input = torch.rand(2, 3)
baseline = torch.zeros(2, 3)
```

**4. Pilih algoritma, buat instansnya, lalu terapkan**

```python
ig = IntegratedGradients(model)
attributions, delta = ig.attribute(input, baseline, target=0, return_convergence_delta=True)
print('IG Attributions:', attributions)
print('Convergence Delta:', delta)
```

**5. Hasil keluaran**

```
IG Attributions: tensor([[-0.5922, -1.5497, -1.0067],
                         [ 0.0000, -0.2219, -5.1991]])
Convergence Delta: tensor([2.3842e-07, -4.7684e-07])
```

Antarmuka baris perintah (CLI): Tidak dapat dipastikan dari kode sumber (tidak ada titik masuk CLI pada metadata paket yang diberikan).

## Arsitektur

Struktur utama repositori:

```
captum/
├── .conda/meta.yaml      # resep paket conda
├── captum/               # paket Python utama
│   ├── _utils/           # utilitas internal (av, common, gradient, progress, sample_gradient, typing, ...)
│   ├── attr/             # algoritma atribusi, model pendukung, dan visualisasi
│   ├── concept/          # interpretabilitas berbasis konsep
│   ├── influence/        # contoh berpengaruh
│   ├── insights/         # (isi tidak dapat dipastikan dari kode sumber)
│   ├── log/              # pencatatan (dummy_log pada paket sumber terbuka)
│   ├── metrics/          # metrik
│   ├── module/           # stochastic gates
│   ├── robust/           # serangan & metrik ketahanan
│   └── py.typed
├── scripts/              # skrip bantu: build_docs.sh, parse_sphinx.py, convert_ipynb_to_mdx.py, dll.
├── sphinx/               # sumber dokumentasi API (reStructuredText)
├── tutorials/            # notebook tutorial, data, gambar, dan model contoh
├── website/              # situs web Docusaurus
├── CITATION
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
```

Beberapa catatan dari kode sumber:

- Kelas dasar atribusi yang diekspor: `Attribution`, `GradientAttribution`, `PerturbationAttribution`, `LayerAttribution`, dan `NeuronAttribution`.
- `captum._utils.av.AV` menyediakan fungsi menyimpan dan memuat *activation vector* per-layer ke disk, termasuk `AVDataset` (turunan `torch.utils.data.Dataset`) untuk akses malas (*lazy*).
- Versi paket dibaca secara dinamis dari `captum.__version__`.

## Tutorial

Notebook tutorial berada di folder [`tutorials`](tutorials/). Untuk menjalankannya, ekstra `tutorials` (`torchtext`, `torchvision`) dapat dipasang. Beberapa notebook memerlukan paket tambahan yang disebutkan di dalam notebook masing-masing (misalnya TCAV NLP menyebut `spacy`, `scipy`, `sklearn`, dan `PIL`).

| Kategori | Tutorial |
|---|---|
| Pengantar | `Titanic_Basic_Interpret` |
| Atribusi | `IMDB_TorchText_Interpret`, `CIFAR_TorchVision_Interpret`, `TorchVision_Interpret`, `Resnet_TorchVision_Ablation`, `Multimodal_VQA_Interpret`, `House_Prices_Regression_Interpret`, `Segmentation_Interpret`, `Distributed_Attribution`, `DLRM_Tutorial`, `Image_and_Text_Classification_LIME`, `Llama2_LLM_Attribution`, `Multimodal_Image_Segment_Attribution`, `Bert_SQUAD_Interpret`, `Bert_SQUAD_Interpret2` |
| Ketahanan | `CIFAR_Captum_Robustness` |
| Konsep | `TCAV_Image`, `TCAV_NLP` |
| Contoh berpengaruh | `TracInCP_Tutorial` |

Folder `tutorials` juga memuat `Detectron2_Instance_Segmentation_Interpret.ipynb`.

## Dokumentasi

Dokumentasi Captum terdiri dari tiga bagian (menurut `CONTRIBUTING.md`):

1. Dokumentasi Docusaurus (folder `website`).
2. Referensi API yang dihasilkan otomatis dari *docstring* dengan [Sphinx](http://www.sphinx-doc.org) (sumber `.rst` di `sphinx/source`).
3. Tutorial notebook Jupyter (folder `tutorials`).

Untuk membangun dokumentasi dan menyajikannya secara lokal, jalankan dari root repositori:

```bash
./scripts/build_docs.sh
```

Prasyarat yang tercantum pada `CONTRIBUTING.md`: [Node](https://nodejs.org/en/) >= 8.x dan [Yarn](https://yarnpkg.com/en/) >= 1.5.

## Panduan Kontribusi

Kontribusi sangat diterima. Ringkasan dari [`CONTRIBUTING.md`](CONTRIBUTING.md):

1. Untuk algoritma baru, fitur baru, atau perbaikan *bug* yang belum ada di [daftar *issue*](https://github.com/pytorch/captum/issues), buat *issue* terlebih dahulu. Jika perubahan memerlukan perubahan API atau perubahan kode besar, tim dapat meminta dokumen desain.
2. Untuk *issue* yang sudah ada, beri komentar bahwa Anda ingin mengerjakannya.
3. Lakukan *fork* repositori dan buat *branch* dari `master`.
4. Tambahkan *unit test* untuk kode yang perlu diuji, dan perbarui dokumentasi jika API berubah.
5. Pastikan seluruh rangkaian tes lulus, dan kode lolos pemeriksaan format `ufmt`/`black` dan `flake8`.

**Gaya kode**

```bash
ufmt format .
flake8 .
```

**Pengecekan tipe** (menggunakan [Pyrefly](https://pyrefly.org/)):

```bash
pyrefly check captum \
  --project-excludes='**/fb/**' \
  --python-version=3.10 \
  --permissive-ignores \
  --untyped-def-behavior=check-and-infer-return-any
```

**Pengujian unit**

```bash
pytest -ra
# atau
python -m unittest
# dengan laporan cakupan
pytest -ra --cov=. --cov-report term-missing
```

Untuk detail lebih lanjut, lihat [Contributing Guidelines](https://captum.ai/docs/contribution_guidelines). Proyek ini memiliki [Kode Etik](CODE_OF_CONDUCT.md). Dengan berkontribusi, Anda setuju bahwa kontribusi Anda dilisensikan di bawah berkas `LICENSE`.

Untuk pengungkapan keamanan, `CONTRIBUTING.md` menyebut program *bounty* Facebook (<https://www.facebook.com/whitehat/>) dan meminta agar celah keamanan tidak dilaporkan sebagai *issue* publik.

## Metadata Paket

| Kolom | Nilai |
|---|---|
| Nama | `captum` |
| Versi | `0.9.0` (`captum.__version__`) |
| Deskripsi | Model Interpretability for PyTorch |
| Python | `>=3.10` |
| Lisensi | BSD-3-Clause |
| Status pengembangan | Development Status :: 5 - Production/Stable |
| Kata kunci | Model Interpretability, Model Understanding, Feature Importance, Neuron Importance, Data Attribution, Explainable AI, PyTorch |
| Build backend | `setuptools.build_meta` (`setuptools>=61.0`, `wheel`) |
| Dependensi | `matplotlib`, `numpy`, `packaging`, `torch>=2.3`, `tqdm`, `typing_extensions>=4.4` |

Dependensi `run` pada resep conda (`.conda/meta.yaml`): `numpy`, `pytorch>=2.3`, `matplotlib-base`, `tqdm`, `packaging`.

## Sitasi

Jika Anda menggunakan Captum dalam riset, silakan sitasi:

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

## Lisensi

Captum dirilis di bawah **BSD 3-Clause License**. Hak cipta © 2019, PyTorch team. Lihat berkas [`LICENSE`](LICENSE) untuk teks lengkap.

## Kontak / Penulis

- Penulis (metadata paket): PyTorch Team
- Pelaporan pelanggaran Kode Etik: <conduct@pytorch.org>
- Diskusi dan pelaporan masalah: [GitHub Issues](https://github.com/pytorch/captum/issues)