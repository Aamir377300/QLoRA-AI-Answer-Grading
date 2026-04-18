# 🚀 Free API Setup - Google Colab (5 minutes)

This gives you a **completely free API** for your fine-tuned model using Google Colab's free GPU.

## Step 1: Upload Notebook to Colab

1. Go to: https://colab.research.google.com/
2. Click **"File"** → **"Upload notebook"**
3. Upload: `API_on_Colab.ipynb` (from this folder)
4. **IMPORTANT**: Click **"Runtime"** → **"Change runtime type"** → Select **"T4 GPU"** → **"Save"**

## Step 2: Run the Notebook

1. Click **"Runtime"** → **"Run all"** (or press Ctrl+F9)
2. Wait for all cells to complete (5-10 minutes first time)
3. Look for output that says:

```
🚀 YOUR API IS LIVE!
📍 API URL: https://xxxx-xx-xxx-xxx-xxx.ngrok-free.app
```

4. **COPY THAT URL!** You'll need it for your React app.

## Step 3: Use in React App

Open `react_example.jsx` and replace:

```javascript
const API_URL = "https://YOUR-NGROK-URL-HERE.ngrok-free.app";
```

With your actual URL from Colab.

## Step 4: Test It

In your React app:

```javascript
const grade = await fetch("https://YOUR-URL.ngrok-free.app/evaluate", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    question: "What is photosynthesis?",
    reference: "Photosynthesis is the process by which plants use sunlight to make food.",
    student: "Plants use sun to make oxygen."
  })
});

const result = await grade.json();
console.log(result.result); // The AI's grading
```

## Important Notes

### ✅ Pros:
- **100% Free** - Uses Google Colab's free GPU
- **No credit card needed**
- **Works immediately**
- **Full control** - You can modify the code

### ⚠️ Limitations:
- **Must keep Colab notebook running** - If you close it, API stops
- **URL changes** - Each time you restart the notebook, you get a new URL
- **12-hour limit** - Colab disconnects after 12 hours of inactivity
- **Not for production** - Good for testing/development only

### 🔄 When Colab Disconnects:
1. Just run the notebook again
2. Copy the new URL
3. Update your React app with the new URL

## Troubleshooting

### "Model not found" error
- Make sure you selected **T4 GPU** in Runtime settings
- Wait for Cell 2 to fully complete (shows "✅ Model loaded and ready!")

### "Connection refused" in React
- Check that the Colab notebook is still running
- Make sure you copied the full URL including `https://`
- Check browser console for CORS errors (shouldn't happen, but if it does, let me know)

### "ngrok not found"
- The notebook installs it automatically
- If error persists, add this to Cell 1: `!pip install pyngrok`

## Alternative: Keep It Running Longer

If you want the API to stay up longer:
1. Install a browser extension like "Colab Auto Clicker"
2. Or: Click in the Colab notebook every few hours to keep it active
3. Or: Pay for Colab Pro ($10/month) for longer sessions

## For Production Use

When you're ready to deploy permanently:
1. Use HuggingFace Spaces with GPU (paid)
2. Or deploy to AWS/GCP with GPU instance
3. Or use Replicate.com (pay per use)

But for now, this free Colab solution is perfect for testing your React app!

---

## Quick Test (Before React)

After running the notebook, test the API with curl:

```bash
curl -X POST "https://YOUR-URL.ngrok-free.app/evaluate" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is photosynthesis?",
    "reference": "Plants use sunlight to make food",
    "student": "Plants make food from sun"
  }'
```

You should see a JSON response with the grading!
