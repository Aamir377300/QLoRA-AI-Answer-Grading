# Project Structure

This document describes the organization of the Fine-Tuning with QLoRA project.

## Directory Structure

```
Fine-Tuning_With_QLoRA/
├── deploy_to_spaces/          # HuggingFace Spaces deployment
│   ├── app.py                 # Gradio web interface
│   ├── requirements.txt       # Dependencies for Spaces
│   └── README.md              # Deployment instructions
│
├── docs/                      # Documentation
│   ├── COLAB_API_SUMMARY.md   # API deployment overview
│   ├── FREE_API_GUIDE.md      # Free API setup guide
│   └── QUICK_REFERENCE.txt    # Quick reference card
│
├── examples/                  # Code examples
│   ├── inference.py           # Local inference script
│   ├── simple_question.py     # Simple Q&A example
│   ├── test_colab_api.py      # API testing script
│   └── react_example.jsx      # React integration example
│
├── notebooks/                 # Jupyter notebooks
│   ├── QLoRA_Fine-Tuning.ipynb    # Main training notebook
│   └── API_on_Colab.ipynb         # API deployment notebook
│
├── .gitignore                 # Git ignore rules
├── CONTRIBUTING.md            # Contribution guidelines
├── LICENSE                    # MIT License
├── README.md                  # Main documentation
└── requirements.txt           # Python dependencies
```

## File Descriptions

### Root Files

- **README.md**: Main project documentation with quick start guide
- **requirements.txt**: Python package dependencies
- **CONTRIBUTING.md**: Guidelines for contributors
- **LICENSE**: MIT License
- **.gitignore**: Files and folders to exclude from git

### Notebooks

- **QLoRA_Fine-Tuning.ipynb**: Complete training pipeline for fine-tuning Mistral-7B
- **API_on_Colab.ipynb**: Deploy model as REST API on Google Colab

### Examples

- **inference.py**: Full local inference example with model loading
- **simple_question.py**: Minimal example for quick testing
- **test_colab_api.py**: Test script for Colab API endpoint
- **react_example.jsx**: React component showing API integration

### Documentation

- **FREE_API_GUIDE.md**: Step-by-step guide for free API deployment
- **COLAB_API_SUMMARY.md**: Complete overview of API solution
- **QUICK_REFERENCE.txt**: Quick command reference card

### Deployment

- **deploy_to_spaces/**: Everything needed for HuggingFace Spaces
  - **app.py**: Gradio interface
  - **requirements.txt**: Spaces dependencies
  - **README.md**: Deployment instructions

## Excluded from Git

The following are excluded via `.gitignore`:

- `model/` - Model checkpoints (too large for git)
- `__pycache__/` - Python cache files
- `.ipynb_checkpoints/` - Jupyter checkpoints
- `.env` - Environment variables
- IDE-specific files (`.vscode/`, `.idea/`)

## Getting Started

1. **Training**: Open `notebooks/QLoRA_Fine-Tuning.ipynb` in Google Colab
2. **Inference**: Run `python examples/inference.py`
3. **API**: Open `notebooks/API_on_Colab.ipynb` in Colab
4. **Deployment**: Follow `deploy_to_spaces/README.md`

## Model Files

Model checkpoints are stored locally in the `model/` directory but excluded from git due to size. The fine-tuned model is available on HuggingFace Hub:

- **Repository**: [AaBk786/mistral-7b-answer-reviewer](https://huggingface.co/AaBk786/mistral-7b-answer-reviewer)

## Maintenance

- Keep dependencies updated in `requirements.txt`
- Update documentation when adding new features
- Test examples before committing changes
- Follow contribution guidelines in `CONTRIBUTING.md`
