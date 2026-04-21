"""
Test script for your Colab API
Run this after starting the Colab notebook to verify the API works
"""

import requests
import json

# ⚠️ REPLACE THIS with your actual ngrok URL from Colab
API_URL = "https://YOUR-NGROK-URL-HERE.ngrok-free.app"

def test_health_check():
    """Test if the API is running"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{API_URL}/")
        print(f"✅ Status: {response.status_code}")
        print(f"✅ Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure:")
        print("  1. Your Colab notebook is running")
        print("  2. You updated API_URL with your actual ngrok URL")
        return False

def test_evaluate():
    """Test the evaluate endpoint"""
    print("\n🧪 Testing evaluate endpoint...")
    
    test_data = {
        "question": "What is photosynthesis?",
        "reference": "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and glucose.",
        "student": "Plants use sunlight to make food."
    }
    
    try:
        response = requests.post(
            f"{API_URL}/evaluate",
            headers={"Content-Type": "application/json"},
            json=test_data
        )
        
        print(f"✅ Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n📝 Question: {test_data['question']}")
            print(f"📚 Reference: {test_data['reference']}")
            print(f"👨‍🎓 Student: {test_data['student']}")
            print(f"\n🤖 AI Grading:\n{result['result']}")
            return True
        else:
            print(f"❌ Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_multiple_examples():
    """Test with multiple examples"""
    print("\n🧪 Testing multiple examples...")
    
    examples = [
        {
            "question": "What is the capital of France?",
            "reference": "Paris is the capital of France.",
            "student": "Paris"
        },
        {
            "question": "What is 2 + 2?",
            "reference": "2 + 2 equals 4.",
            "student": "5"
        },
        {
            "question": "What is gravity?",
            "reference": "Gravity is a force that attracts objects with mass toward each other.",
            "student": "Gravity pulls things down to Earth."
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n--- Example {i} ---")
        try:
            response = requests.post(
                f"{API_URL}/evaluate",
                headers={"Content-Type": "application/json"},
                json=example,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Q: {example['question']}")
                print(f"Student: {example['student']}")
                print(f"Grade: {result['result'][:100]}...")  # First 100 chars
            else:
                print(f"❌ Failed: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("="*60)
    print("🚀 Testing Your Colab API")
    print("="*60)
    
    if "YOUR-NGROK-URL-HERE" in API_URL:
        print("\n⚠️  ERROR: You need to update API_URL first!")
        print("   1. Run your Colab notebook")
        print("   2. Copy the ngrok URL it prints")
        print("   3. Replace API_URL in this file")
        print("   4. Run this script again")
    else:
        # Run tests
        if test_health_check():
            if test_evaluate():
                print("\n" + "="*60)
                print("✅ ALL TESTS PASSED!")
                print("="*60)
                print("\nYour API is working! You can now use it in your React app.")
                print(f"API URL: {API_URL}")
                
                # Ask if user wants to test more examples
                test_more = input("\nTest with more examples? (y/n): ")
                if test_more.lower() == 'y':
                    test_multiple_examples()
            else:
                print("\n❌ Evaluate test failed")
        else:
            print("\n❌ Health check failed")
