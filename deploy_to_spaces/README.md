---
title: Fine Tuning
emoji: 🎓
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# Answer Reviewer - Fine-tuned Mistral-7B

This Space hosts a fine-tuned Mistral-7B model that evaluates student answers by comparing them to reference answers.

## Model
- Base: mistralai/Mistral-7B-Instruct-v0.2
- Adapter: AaBk786/mistral-7b-answer-reviewer
- Fine-tuning: QLoRA (4-bit quantization)

## Usage
1. Enter a question
2. Provide the reference (correct) answer
3. Enter the student's answer
4. Get AI-powered grading and feedback

## Hardware Requirements
This Space requires GPU hardware to run. Make sure to:
1. Go to Settings → Hardware
2. Select "GPU (T4 small)" or higher
3. Wait for rebuild to complete
