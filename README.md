# Fine-Tuning with QLoRA

A complete implementation of fine-tuning large language models using QLoRA (Quantized Low-Rank Adaptation) for efficient training on consumer hardware.

## Overview

This project demonstrates how to fine-tune Mistral-7B-Instruct-v0.2 using QLoRA, a parameter-efficient fine-tuning technique that enables training large models with limited GPU memory.

**Model**: [AaBk786/mistral-7b-answer-reviewer](https://huggingface.co/AaBk786/mistral-7b-answer-reviewer)

## Features

- ✅ 4-bit quantization using bitsandbytes
- ✅ LoRA adapters for efficient training
- ✅ Training on Google Colab (free T4 GPU)
- ✅ Deployment options (HuggingFace Spaces, Colab API)
- ✅ React integration examples
- ✅ Local inference scripts

## Project Structure

```
├── notebooks/
│   ├── QLoRA_Fine-Tuning.ipynb    # Main training notebook
│   └── API_on_Colab.ipynb         # Deploy as API on Colab
├── examples/
│   ├── inference.py               # Local inference example
│   ├── simple_question.py         # Simple Q&A example
│   ├── test_colab_api.py          # Test Colab API
│   └── react_example.jsx          # React integration
├── deploy_to_spaces/
│   ├── app.py                     # Gradio app for HF Spaces
│   ├── requirements.txt           # Dependencies
│   └── README.md                  # Deployment guide
├── docs/
│   ├── COLAB_API_SUMMARY.md       # API deployment overview
│   ├── FREE_API_GUIDE.md          # Free API setup guide
│   └── QUICK_REFERENCE.txt        # Quick reference card
└── README.md                      # This file
```

## Quick Start

### 1. Training

Open `notebooks/QLoRA_Fine-Tuning.ipynb` in Google Colab:

1. Runtime → Change runtime type → T4 GPU
2. Run all cells
3. Model will be saved to HuggingFace Hub

### 2. Inference

**Local inference:**
```python
python examples/inference.py
```

**Free API (Colab):**
1. Open `notebooks/API_on_Colab.ipynb` in Colab
2. Run all cells
3. Copy the generated URL
4. Use in your application

### 3. Deployment

**HuggingFace Spaces:**
```bash
cd deploy_to_spaces
# Follow instructions in deploy_to_spaces/README.md
```

## Requirements

```
transformers>=4.36.0
peft>=0.7.0
accelerate>=0.25.0
bitsandbytes>=0.41.0
torch>=2.1.0
```

## Usage Examples

### Python

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel
import torch

# Load model
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

base_model = AutoModelForCausalLM.from_pretrained(
    "mistralai/Mistral-7B-Instruct-v0.2",
    quantization_config=bnb_config,
    device_map="auto"
)

model = PeftModel.from_pretrained(base_model, "AaBk786/mistral-7b-answer-reviewer")
tokenizer = AutoTokenizer.from_pretrained("AaBk786/mistral-7b-answer-reviewer")

# Inference
prompt = "[INST] Your prompt here [/INST]"
inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
outputs = model.generate(**inputs, max_new_tokens=200)
response = tokenizer.decode(outputs[0], skip_special_tokens=True)
```

### React

```javascript
const API_URL = "https://your-api-url.ngrok-free.app";

const response = await fetch(`${API_URL}/evaluate`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    question: "What is photosynthesis?",
    reference: "Plants use sunlight to make food.",
    student: "Plants make oxygen from sun."
  })
});

const result = await response.json();
console.log(result.result);
```

## Documentation

- [Free API Setup Guide](docs/FREE_API_GUIDE.md) - Deploy free API on Colab
- [API Summary](docs/COLAB_API_SUMMARY.md) - Complete API overview
- [Quick Reference](docs/QUICK_REFERENCE.txt) - Quick command reference
- [Deployment Guide](deploy_to_spaces/README.md) - HuggingFace Spaces deployment

## Model Details

- **Base Model**: mistralai/Mistral-7B-Instruct-v0.2
- **Fine-tuned Model**: AaBk786/mistral-7b-answer-reviewer
- **Method**: QLoRA (4-bit quantization + LoRA adapters)
- **Target Modules**: q_proj, v_proj
- **LoRA Rank**: 16
- **LoRA Alpha**: 32

## Hardware Requirements

- **Training**: Google Colab T4 GPU (free tier)
- **Inference**: 
  - GPU: 15GB VRAM (T4 or better)
  - CPU: Possible but slow (not recommended)

## License

MIT License - see [LICENSE](LICENSE) file for details

## Acknowledgments

- [QLoRA Paper](https://arxiv.org/abs/2305.14314)
- [PEFT Library](https://github.com/huggingface/peft)
- [Mistral AI](https://mistral.ai/)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Contact

- HuggingFace: [@AaBk786](https://huggingface.co/AaBk786)
- Model: [mistral-7b-answer-reviewer](https://huggingface.co/AaBk786/mistral-7b-answer-reviewer)
