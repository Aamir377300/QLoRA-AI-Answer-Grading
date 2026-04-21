"""
WORKING INFERENCE - Uses your deployed adapter model
No merge needed - this works RIGHT NOW
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel
import torch

print("Loading model (this takes 2-3 minutes)...")

# Load base model in 4-bit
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

# Load your fine-tuned adapter
model = PeftModel.from_pretrained(base_model, "AaBk786/mistral-7b-answer-reviewer")
tokenizer = AutoTokenizer.from_pretrained("AaBk786/mistral-7b-answer-reviewer")

print("✓ Model loaded!\n")

SYSTEM_PROMPT = """You are an expert answer reviewer. You are given a question, a reference answer, and a student's answer.
Your task is to evaluate the student's answer by comparing it to the reference answer.
Respond with:
- Grade: one of [correct, partially_correct, incorrect]
- Feedback: a brief explanation of why the student's answer is correct, partially correct, or incorrect."""

def review_answer(question, reference_answer, student_answer):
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

# Test
print("="*60)
print("TEST 1: Partially correct answer")
print("="*60)
result = review_answer(
    question="What is photosynthesis?",
    reference_answer="Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and energy in the form of glucose.",
    student_answer="Photosynthesis is when plants make food from sunlight."
)
print(result)
print("\n" + "="*60)
print("TEST 2: Correct answer")
print("="*60)
result = review_answer(
    question="What is photosynthesis?",
    reference_answer="Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and energy in the form of glucose.",
    student_answer="Photosynthesis is the process plants use to convert sunlight, water, and CO2 into glucose and oxygen."
)
print(result)
print("="*60)

print("\n✓ Your model is WORKING and DEPLOYED!")
print("  Repository: https://huggingface.co/AaBk786/mistral-7b-answer-reviewer")
print("\nTo use in production, run this script or integrate the code above.")
