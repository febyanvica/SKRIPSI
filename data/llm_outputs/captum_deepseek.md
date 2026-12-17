# Captum

Model Interpretability for PyTorch

Captum is a model interpretability and understanding library for PyTorch. "Captum" means comprehension in Latin, and the library contains general purpose implementations of integrated gradients, saliency maps, smoothgrad, vargrad and others for PyTorch models. It has quick integration for models built with domain-specific libraries such as torchvision, torchtext, and others.

## Key Features

- **Multi-Modal** — Supports interpretability of models across modalities including vision, text, and more.
- **Built on PyTorch** — Supports most types of PyTorch models and can be used with minimal modification to the original neural network.
- **Extensible** — Open source, generic library for interpretability research. Easily implement and benchmark new algorithms.

## Installation

### Prerequisites

- Python `>=3.10`
- PyTorch `>=2.3`

### Via pip

```bash
pip install captum
```

### Via conda (recommended)

```bash
conda install captum -c pytorch
```

### Development installation

To get the development installation with all the necessary dependencies for linting, testing, and building the documentation:

```bash
git clone https://github.com/pytorch/captum.git
cd captum
pip install -e .[dev]
```

## Quick Start

### 1. Install Captum

See the [Installation](#installation) section above.

### 2. Create and prepare a model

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

### 3. To make computations deterministic, fix random seeds

```python
torch.manual_seed(123)
np.random.seed(123)
```

### 4. Define input and baseline tensors

```python
input = torch.rand(2, 3)
baseline = torch.zeros(2, 3)
```

### 5. Select an algorithm to instantiate and apply (Integrated Gradients in this example)

```python
ig = IntegratedGradients(model)
attributions, delta = ig.attribute(input, baseline, target=0, return_convergence_delta=True)
print('IG Attributions:', attributions)
print('Convergence Delta:', delta)
```

### 6. View output

```
IG Attributions: tensor([[-0.5922, -1.5497, -1.0067],
                         [ 0.0000, -0.2219, -5.1991]])
Convergence Delta: tensor([2.3842e-07, -4.7684e-07])
```

## Main Features

### Attribution algorithms (`captum.attr`)

**Primary attribution**

- `IntegratedGradients`
- `DeepLift`, `DeepLiftShap`
- `InputXGradient`
- `Saliency`
- `GuidedBackprop`, `Deconvolution`
- `GuidedGradCam`
- `FeatureAblation`, `FeaturePermutation`
- `Occlusion`
- `ShapleyValueSampling`, `ShapleyValues`
- `LimeBase`, `Lime`
- `LRP`
- `BaselineKernelShap`, `KernelShap`, `RandomBaselineKernelShap`
- `GradientShap`
- `NoiseTunnel`
- `DataLoaderAttribution`
- LLM attribution: `LLMAttribution`, `LLMGradientAttribution`, `RemoteLLMAttribution`, `RemoteLLMProvider`, `VLLMProvider`

**Layer attribution**

- `LayerConductance`
- `LayerActivation`
- `InternalInfluence`
- `LayerGradientXActivation`
- `LayerGradCam`
- `LayerDeepLift`, `LayerDeepLiftShap`
- `LayerGradientShap`
- `LayerIntegratedGradients`
- `LayerFeatureAblation`
- `LayerFeaturePermutation`
- `LayerLRP`

**Neuron attribution**

- `NeuronGradient`
- `NeuronIntegratedGradients`
- `NeuronConductance`
- `NeuronDeepLift`, `NeuronDeepLiftShap`
- `NeuronGradientShap`
- `NeuronGuidedBackprop`, `NeuronDeconvolution`
- `NeuronFeatureAblation`

**Base classes and utilities**

- `Attribution`, `GradientAttribution`, `PerturbationAttribution`, `NeuronAttribution`, `LayerAttribution`
- `ProductBaselines`
- `InterpretableInput`, `TextTokenInput`, `TextTemplateInput`, `TextSegmentInput`, `ImageMaskInput`
- `InterpretableEmbeddingBase`, `TokenReferenceBase`, `configure_interpretable_embedding_layer`, `remove_interpretable_embedding_layer`
- Summarizers and stats: `Summarizer`, `SummarizerSingleTensor`, `ClassSummarizer`, `CommonStats`, `Mean`, `StdDev`, `MSE`, `Var`, `Min`, `Max`, `Sum`, `Count`, `StatValue`
- `visualization`

### Concept-based interpretability (`captum.concept`)

The `captum.concept` module provides concept-based model interpretability, including TCAV (Testing with Concept Activation Vectors), as demonstrated in the `TCAV_Image` and `TCAV_NLP` tutorials.

### Influence and data attribution (`captum.influence`)

The `captum.influence` module provides data attribution methods, demonstrated in the `TracInCP_Tutorial` (identifying influential and mis-labelled examples with TracInCP).

### Robustness (`captum.robust`)

The `captum.robust` module provides robustness tools:

- `FGSM`
- `PGD`
- `AttackComparator`
- `MinParamPerturbation`

### Metrics (`captum.metrics`)

The `captum.metrics` module provides interpretability metrics.

### Model understanding / insights (`captum.insights`)

The `captum.insights` module provides model insights.

### Stochastic gates (`captum.module`)

The `captum.module` module provides stochastic gate modules:

- `BinaryConcreteStochasticGates`
- `GaussianStochasticGates`
- `StochasticGatesBase`

### Logging (`captum.log`)

The `captum.log` module exposes `log`, `log_usage`, `TimedLog`, `set_environment`, `disable_detailed_logging`, and `patch_methods`.

## Package Metadata

- **Name:** `captum`
- **Version:** `0.9.0` (read dynamically from `captum.__version__`)
- **Description:** Model Interpretability for PyTorch
- **License:** BSD-3-Clause
- **Requires Python:** `>=3.10`
- **Author:** PyTorch Team
- **Keywords:** Model Interpretability, Model Understanding, Feature Importance, Neuron Importance, Data Attribution, Explainable AI, PyTorch

### Dependencies

```
matplotlib
numpy
packaging
torch>=2.3
tqdm
typing_extensions>=4.4
```

### Optional dependency groups

- **`tutorials`**: `torchtext`, `torchvision`
- **`test`**: `pytest`, `pytest-cov`, `parameterized`, `black==26.10.1`, `flake8`, `pyrefly`, `usort==1.1.0`, `ufmt`
- **`optional`**: `openai`, `scikit-learn`, `annoy` — functionality that requires these packages is lazily imported and not required for core functionality
- **`dev`**: `captum[test,optional]`, `sphinx<8.2.0`, `sphinx-autodoc-typehints`, `sphinxcontrib-katex`

## Links

- **Homepage:** https://captum.ai
- **Documentation:** https://captum.ai
- **Source:** https://github.com/pytorch/captum
- **Conda:** https://anaconda.org/pytorch/captum

## Repository Structure

```
captum/
├── captum/
│   ├── attr/          # Attribution algorithms (primary, layer, neuron, LLM)
│   ├── concept/       # Concept-based interpretability (TCAV)
│   ├── influence/     # Influence / data attribution
│   ├── insights/      # Model insights
│   ├── log/           # Logging utilities
│   ├── metrics/       # Interpretability metrics
│   ├── module/        # Stochastic gate modules
│   ├── robust/        # Robustness attacks and metrics
│   └── _utils/        # Shared internal utilities
├── sphinx/            # Sphinx API reference sources
├── tutorials/         # Jupyter notebook tutorials
├── website/           # Docusaurus documentation site
├── scripts/           # Documentation build and utility scripts
├── .conda/            # Conda recipe metadata
├── CITATION
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
```

## Tutorials

Tutorial notebooks are located in the `tutorials/` directory. They are organized on the documentation site into categories including:

- **Introduction to Captum** — Getting started with Captum (`Titanic_Basic_Interpret`)
- **Attribution** — Interpreting text models (`IMDB_TorchText_Interpret`), interpreting vision with CIFAR (`CIFAR_TorchVision_Interpret`), interpreting vision with pretrained models (`TorchVision_Interpret`), feature ablation on images with ResNet (`Resnet_TorchVision_Ablation`), interpreting multimodal models (`Multimodal_VQA_Interpret`), interpreting a regression model of California house prices (`House_Prices_Regression_Interpret`), interpreting semantic segmentation models (`Segmentation_Interpret`), using Captum with `torch.distributed` (`Distributed_Attribution`), interpreting deep learning recommender models (`DLRM_Tutorial`), interpreting vision and text models with LIME (`Image_and_Text_Classification_LIME`), understanding Llama2 with Captum LLM attribution (`Llama2_LLM_Attribution`), image segment attribution for multi-modal LLMs (`Multimodal_Image_Segment_Attribution`), and interpreting BERT (`Bert_SQUAD_Interpret`, `Bert_SQUAD_Interpret2`)
- **Robustness** — Applying robustness attacks and metrics to a CIFAR model and dataset (`CIFAR_Captum_Robustness`)
- **Concept** — TCAV for image classification for a GoogLeNet model (`TCAV_Image`) and TCAV for an NLP sentiment analysis model (`TCAV_NLP`)
- **Influential Examples** — Identifying influential examples and mis-labelled examples with TracInCP (`TracInCP_Tutorial`)

## Contributing

We actively welcome contributions. Please read [CONTRIBUTING.md](CONTRIBUTING.md) for full details and the [Contributing Guidelines](https://captum.ai/docs/contribution_guidelines).

### Development process highlights

**Code style** — Captum uses [ufmt](https://pypi.org/project/ufmt/) and [flake8](https://github.com/PyCQA/flake8). From the repository root:

```bash
ufmt format .
flake8 .
```

**Type hints** — Captum is fully typed using Python 3.10+ type hints and uses [Pyrefly](https://pyrefly.org/) for type checking:

```bash
pyrefly check captum \
  --project-excludes='**/fb/**' \
  --python-version=3.10 \
  --permissive-ignores \
  --untyped-def-behavior=check-and-infer-return-any
```

**Unit tests** — Run with `pytest`:

```bash
pytest -ra
```

or with `unittest`:

```bash
python -m unittest
```

For coverage reports:

```bash
pytest -ra --cov=. --cov-report term-missing
```

**Documentation** — Captum's website is part of this repository (in the `website/` folder) and is built with Docusaurus. The documentation consists of Docusaurus Markdown docs, an API reference auto-generated via Sphinx, and Jupyter notebook tutorials parsed by `nbconvert`. To build the documentation locally:

```bash
./scripts/build_docs.sh
```

### Pull requests

1. Fork the repo and create your branch from `master`.
2. Add unit tests for any code that should be tested.
3. Update the documentation if you change APIs, and make sure it builds.
4. Ensure the test suite passes.
5. Make sure your code passes both `black` and `flake8` formatting checks.

## Code of Conduct

This project adheres to a Code of Conduct available in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Instances of abusive, harassing, or otherwise unacceptable behavior may be reported by contacting the project team at <conduct@pytorch.org>.

## License

Captum is released under the BSD 3-Clause License. See the [LICENSE](LICENSE) file for the full text.

```
BSD 3-Clause License

Copyright (c) 2019, PyTorch team
All rights reserved.
```

## Citation

If you use Captum in your research, please cite:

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

## Contact

- **Author / maintainer:** PyTorch Team
- **Source repository:** https://github.com/pytorch/captum
- **Code of Conduct contact:** <conduct@pytorch.org>

---

**Note:** This README was generated strictly from the provided source code, folder structure, and package metadata. Items not determinable from that material (e.g., CI status badges, exact supported OS versions, or runtime performance claims) have been omitted.