# 🚀 START HERE - Get Your Free API in 5 Minutes

## What You're Getting

A **free, working API** for your fine-tuned model that your React app can call.

```
Your React App  →  API (on Colab GPU)  →  Your Fine-tuned Model  →  Response
```

## The 3-Step Process

### 📤 STEP 1: Upload to Colab (1 minute)

1. Open: https://colab.research.google.com/
2. Click: **File** → **Upload notebook**
3. Select: `API_on_Colab.ipynb` (from this folder)
4. Click: **Runtime** → **Change runtime type**
5. Select: **T4 GPU**
6. Click: **Save**

### ▶️ STEP 2: Run the Notebook (5-10 minutes)

1. Click: **Runtime** → **Run all**
2. Wait for all cells to finish
3. Look for this output:

```
🚀 YOUR API IS LIVE!
📍 API URL: https://1234-56-789-012-345.ngrok-free.app
```

4. **COPY THAT URL!** ← You need this for Step 3

### 💻 STEP 3: Use in Your React App (2 minutes)

Open your React app and add this:

```javascript
// Replace with YOUR actual URL from Step 2
const API_URL = "https://1234-56-789-012-345.ngrok-free.app";

async function gradeAnswer(question, reference, student) {
  const response = await fetch(`${API_URL}/evaluate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, reference, student })
  });
  
  const data = await response.json();
  return data.result;
}

// Use it:
const grade = await gradeAnswer(
  "What is photosynthesis?",
  "Plants use sunlight to make food.",
  "Plants make oxygen."
);

console.log(grade); // AI's grading and feedback
```

## ✅ That's It!

Your React app can now call your fine-tuned AI model for free!

## 🧪 Want to Test First?

Before React, test with this Python script:

1. Open `test_colab_api.py`
2. Replace `API_URL` with your URL from Step 2
3. Run: `python test_colab_api.py`

## 📚 Need More Help?

- **Full guide**: Read `FREE_API_GUIDE.md`
- **React examples**: See `react_example.jsx`
- **Complete summary**: Check `COLAB_API_SUMMARY.md`

## ⚠️ Remember

- Keep the Colab notebook running (don't close the tab)
- URL changes each time you restart the notebook
- Free for 12 hours, then just restart it

## 🎯 Your Files

```
API_on_Colab.ipynb       ← Upload this to Colab
react_example.jsx        ← Copy this code to your React app
test_colab_api.py        ← Test the API (optional)
FREE_API_GUIDE.md        ← Detailed instructions
COLAB_API_SUMMARY.md     ← Complete overview
START_HERE.md            ← You are here!
```

---

## 🚀 Ready? Go to Step 1!

Open https://colab.research.google.com/ and upload `API_on_Colab.ipynb`
