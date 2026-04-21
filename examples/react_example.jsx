// React Component Example - How to use your Colab API

import React, { useState } from 'react';

function AnswerGrader() {
  const [question, setQuestion] = useState('');
  const [reference, setReference] = useState('');
  const [student, setStudent] = useState('');
  const [result, setResult] = useState('');
  const [loading, setLoading] = useState(false);
  
  // ⚠️ REPLACE THIS with the URL from your Colab notebook
  const API_URL = "https://YOUR-NGROK-URL-HERE.ngrok-free.app";

  const gradeAnswer = async () => {
    setLoading(true);
    setResult('');
    
    try {
      const response = await fetch(`${API_URL}/evaluate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          question: question,
          reference: reference,
          student: student
        })
      });
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      setResult(data.result);
    } catch (error) {
      console.error('Error:', error);
      setResult(`Error: ${error.message}. Make sure your Colab notebook is running!`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '20px', maxWidth: '600px', margin: '0 auto' }}>
      <h1>Answer Grader</h1>
      
      <div style={{ marginBottom: '15px' }}>
        <label>Question:</label>
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="What is photosynthesis?"
          style={{ width: '100%', padding: '8px', marginTop: '5px' }}
        />
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label>Reference Answer:</label>
        <textarea
          value={reference}
          onChange={(e) => setReference(e.target.value)}
          placeholder="Photosynthesis is the process..."
          rows={3}
          style={{ width: '100%', padding: '8px', marginTop: '5px' }}
        />
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label>Student Answer:</label>
        <textarea
          value={student}
          onChange={(e) => setStudent(e.target.value)}
          placeholder="Plants use sunlight..."
          rows={3}
          style={{ width: '100%', padding: '8px', marginTop: '5px' }}
        />
      </div>

      <button
        onClick={gradeAnswer}
        disabled={loading || !question || !reference || !student}
        style={{
          padding: '10px 20px',
          backgroundColor: loading ? '#ccc' : '#007bff',
          color: 'white',
          border: 'none',
          borderRadius: '5px',
          cursor: loading ? 'not-allowed' : 'pointer'
        }}
      >
        {loading ? 'Grading...' : 'Grade Answer'}
      </button>

      {result && (
        <div style={{
          marginTop: '20px',
          padding: '15px',
          backgroundColor: '#f8f9fa',
          borderRadius: '5px',
          whiteSpace: 'pre-wrap'
        }}>
          <strong>Result:</strong>
          <p>{result}</p>
        </div>
      )}
    </div>
  );
}

export default AnswerGrader;


// ============================================
// ALTERNATIVE: Simple fetch function
// ============================================

async function gradeAnswerSimple(question, reference, student) {
  const API_URL = "https://YOUR-NGROK-URL-HERE.ngrok-free.app";
  
  const response = await fetch(`${API_URL}/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question, reference, student })
  });
  
  const data = await response.json();
  return data.result;
}

// Usage:
// const grade = await gradeAnswerSimple(
//   "What is photosynthesis?",
//   "Photosynthesis is the process by which plants use sunlight to make food.",
//   "Plants use sun to make oxygen."
// );
// console.log(grade);
