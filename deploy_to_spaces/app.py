"""
HuggingFace Spaces Gradio App
This creates a web API for your model
"""
import gradio as gr
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel
import torch

print("Loading model...")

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

print("Model loaded!")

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

# Create Gradio interface
demo = gr.Interface(
    fn=review_answer,
    inputs=[
        gr.Textbox(label="Question", placeholder="What is photosynthesis?"),
        gr.Textbox(label="Reference Answer", placeholder="Photosynthesis is..."),
        gr.Textbox(label="Student Answer", placeholder="Student's response...")
    ],
    outputs=gr.Textbox(label="Model Response"),
    title="Answer Reviewer - Fine-tuned Mistral-7B",
    description="Grade student answers automatically using a fine-tuned AI model",
    examples=[
        ["What is photosynthesis?", 
         "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and energy in the form of glucose.",
         "Photosynthesis is when plants make food from sunlight."]
    ]
)

if __name__ == "__main__":
    demo.launch()
