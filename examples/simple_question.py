"""
Simple script to ask your model a question using HuggingFace API
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel
import torch

# Your HuggingFace token (optional - model is public)
HF_TOKEN = "your_hf_token_here"

print("Loading model...")

# Load base model in 4-bit
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16
)

base_model = AutoModelForCausalLM.from_pretrained(
    "mistralai/Mistral-7B-Instruct-v0.2",
    quantization_config=bnb_config,
    device_map="auto",
    token=HF_TOKEN
)

# Load your adapter
model = PeftModel.from_pretrained(base_model, "AaBk786/mistral-7b-answer-reviewer", token=HF_TOKEN)
tokenizer = AutoTokenizer.from_pretrained("AaBk786/mistral-7b-answer-reviewer", token=HF_TOKEN)

print("✓ Model ready!\n")

SYSTEM_PROMPT = """You are an expert answer reviewer. You are given a question, a reference answer, and a student's answer.
Your task is to evaluate the student's answer by comparing it to the reference answer.
Respond with:
- Grade: one of [correct, partially_correct, incorrect]
- Feedback: a brief explanation of why the student's answer is correct, partially correct, or incorrect."""

def ask_question(question, reference_answer, student_answer):
    """Ask your model to grade a student answer"""
    prompt = f"""[INST] {SYSTEM_PROMPT}

Question: {question}
Reference Answer: {reference_answer}
Student Answer: {student_answer}
[/INST]"""
    
    model.eval()
    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        temperature=0.1,
        do_sample=True
    )
    response = tokenizer.decode(outputs[0], skip_special_tokens=True).split('[/INST]')[-1].strip()
    return response

# Example usage
if __name__ == "__main__":
    # Ask a simple question
    result = ask_question(
        question="What is the capital of France?",
        reference_answer="The capital of France is Paris.",
        student_answer="Paris"
    )
    
    print("="*60)
    print("QUESTION: What is the capital of France?")
    print("REFERENCE: The capital of France is Paris.")
    print("STUDENT: Paris")
    print("="*60)
    print("MODEL RESPONSE:")
    print(result)
    print("="*60)
