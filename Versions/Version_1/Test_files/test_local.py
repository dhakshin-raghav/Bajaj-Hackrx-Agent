import requests
import json

def test_local_endpoint():
    """Test the new local document endpoint"""
    
    # API configuration
    api_url = "http://localhost:8000/api/v1/hackrx/local"
    
    # Request payload
    payload = {
        "document_path": "./files/doc2.pdf",  # Replace with your PDF file path
        "questions": [
            "What are Claim Documents Needed For Pet Care ?"
        ]
    }
    
    # Headers
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        # Make the API call
        response = requests.post(api_url, json=payload, headers=headers)
        
        # Check if request was successful
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print("Answers:")
            for i, answer in enumerate(result.get("answers", []), 1):
                print(f"{i}. {answer}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection error: Make sure the server is running on localhost:8000")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_local_endpoint() 