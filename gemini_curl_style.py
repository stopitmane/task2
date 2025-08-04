import requests
import os
from dotenv import load_dotenv

def setup_api_key():
    """Load API key from environment variables"""
    load_dotenv()
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in your .env file.")
    
    return api_key

def query_gemini_api(question):
    """Query Gemini API using the same structure as the curl command"""
    api_key = setup_api_key()
    
    # API endpoint (using gemini-2.0-flash as shown in curl command)
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    
    # Headers matching the curl command
    headers = {
        'Content-Type': 'application/json',
        'X-goog-api-key': api_key
    }
    
    # Request body matching the curl command structure
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": question
                    }
                ]
            }
        ]
    }
    
    try:
        # Make the POST request
        response = requests.post(url, headers=headers, json=data)
        
        # Check if request was successful
        response.raise_for_status()
        
        # Parse the response
        result = response.json()
        
        # Extract the text from the response
        if 'candidates' in result and len(result['candidates']) > 0:
            content = result['candidates'][0]['content']
            if 'parts' in content and len(content['parts']) > 0:
                return content['parts'][0]['text']
            else:
                return "No text found in response"
        else:
            return "No candidates found in response"
            
    except requests.exceptions.RequestException as e:
        return f"Request error: {str(e)}"
    except KeyError as e:
        return f"Response parsing error: {str(e)}"
    except Exception as e:
        return f"Unexpected error: {str(e)}"

def main():
    """Main function to run the Gemini API query"""
    try:
        # Define the question
        question = "Who is Donald Trump?"
        
        print("🤖 Google Gemini API (curl-style) - Donald Trump Information")
        print("=" * 60)
        print(f"Question: {question}")
        print("-" * 60)
        
        # Get response from Gemini API
        response = query_gemini_api(question)
        
        print("Answer:")
        print(response)
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 Make sure you have:")
        print("1. Created a .env file with your GEMINI_API_KEY")
        print("2. Installed the required packages (pip install requests python-dotenv)")

if __name__ == "__main__":
    main() 