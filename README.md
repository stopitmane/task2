# Google Gemini API - Donald Trump Information

This Python script uses the Google Gemini API to answer questions about Donald Trump.

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Your API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Create a new API key
4. Copy the API key

### 3. Create Environment File
Create a `.env` file in the project directory with your API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```

### 4. Run the Script
```bash
python gemini_api.py
```

## Features
- Uses Google's Gemini Pro model
- Secure API key management with environment variables
- Error handling and user-friendly messages
- Clean output formatting

## Requirements
- Python 3.7+
- Google Gemini API key
- Internet connection

## Output
The script will display:
- The question being asked
- Gemini's response about Donald Trump
- Any errors if they occur

## Security Note
- Never commit your `.env` file to version control
- Keep your API key secure and private 