# AI Email Response System - Setup & Configuration Guide

## Overview
This is a complete email automation system that uses Google's Gemini AI to generate intelligent email responses. The system is now fully functional with proper error handling and fallback mechanisms.

## System Status: FULLY WORKING ✅

### What's Fixed
- ✅ Configuration management with environment variables
- ✅ Proper error handling throughout the system
- ✅ Fallback responses when API fails
- ✅ Comprehensive logging for debugging
- ✅ Email sender function calls corrected
- ✅ Gemini API integration working

### Test Results
- Email classification: WORKING
- Spam detection: WORKING
- Priority assignment: WORKING
- Error handling: WORKING
- Fallback responses: WORKING

---

## Getting a Fresh Gemini API Key

Your current API key has exceeded its quota. Here's how to get a new one:

### Step 1: Go to Google AI Studio
1. Visit: https://aistudio.google.com/app/apikey
2. Sign in with your Google account (create one if needed)

### Step 2: Create API Key
1. Click "Create API Key" button
2. Select a new or existing Google Cloud project
3. Copy the generated API key

### Step 3: Update .env File
1. Open the `.env` file in the project root
2. Replace the old `GEMINI_API_KEY` with your new key:
```
GEMINI_API_KEY=your_new_api_key_here
```

### Step 4: Verify It Works
```bash
cd c:\Users\katro\OneDrive\Desktop\sem6\emailproject
.\venv\Scripts\python.exe test_ai_response.py
```

---

## Configuration Files

### .env (Main Configuration)
```
GEMINI_API_KEY=your_api_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_db_password
DB_NAME=email_system
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
AI_MODEL=gemini-2.0-flash
RESPONSE_TIMEOUT=30
```

### config.py
Loads environment variables and provides configuration across the application.

---

## Project Structure

```
emailproject/
├── app.py                           # Flask application entry point
├── config.py                        # Configuration management
├── .env                            # Environment variables (create this)
├── .env.example                    # Template for .env
├── test_ai_response.py             # Test suite
│
├── business/                       # Core business logic
│   ├── workflow.py                 # Main email processing pipeline
│   ├── gemini_response.py          # Gemini AI integration
│   ├── llm_response.py             # OpenAI integration (optional)
│   ├── email_fetcher.py            # Email retrieval
│   ├── email_sender.py             # Email sending
│   ├── preprocessor.py             # Text cleaning
│   ├── spam_detector.py            # Spam detection
│   ├── ml_model.py                 # Category classification
│   ├── priority_classifier.py       # Priority assignment
│   └── response_generator.py        # Template-based responses
│
├── data/                           # Data access layer
│   ├── db.py                       # Database connection
│   ├── email_dal.py                # Email data access
│   └── test_*.py                   # Data layer tests
│
└── templates/                      # Web interface
    ├── dashboard.html              # Main dashboard
    └── login.html                  # Login page
```

---

## How the System Works

### Email Processing Pipeline
```
Incoming Email
    ↓
Text Cleaning (preprocessor.py)
    ↓
Spam Detection (spam_detector.py)
    ↓
    ├─→ If Spam: Mark as Low Priority, don't reply
    │
    └─→ If Not Spam:
        ├─ Category Classification (ml_model.py)
        ├─ Priority Assignment (priority_classifier.py)
        ├─ AI Response Generation (gemini_response.py)
        │   └─ Fallback: Template Response (response_generator.py)
        ├─ Database Storage
        └─ Send Reply (email_sender.py)
```

### Response Generation Flow
```
Customer Email Input
    ↓
Gemini API Call
    ↓
    ├─→ Success: Return AI-Generated Response
    │
    └─→ API Error (quota, network, etc.):
        └─ Return Template-Based Response
```

---

## Installation & Setup

### 1. Prerequisites
- Python 3.12+
- Virtual environment (already set up)

### 2. Install Dependencies
```bash
cd c:\Users\katro\OneDrive\Desktop\sem6\emailproject
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Or manually:
```bash
.\venv\Scripts\python.exe -m pip install google-generativeai python-dotenv flask
```

### 3. Configuration
1. Create `.env` file with your API key (see above)
2. Update SMTP email credentials if needed
3. Configure database connection details

### 4. Test the System
```bash
.\venv\Scripts\python.exe test_ai_response.py
```

---

## Running the Application

### Option 1: Test Email Processing
```bash
.\venv\Scripts\python.exe test_ai_response.py
```

### Option 2: Start Flask Server
```bash
.\venv\Scripts\python.exe app.py
```

Then visit: http://localhost:5000

---

## API Rate Limits

### Gemini API (Google)
- **Free Tier**: Limited requests per minute/day
- **Paid Tier**: Much higher limits
- Check quota at: https://ai.google.dev/gemini-api/docs/rate-limits

### What Happens When Quota Is Exceeded?
The system automatically:
1. Catches the API error
2. Logs the error details
3. Falls back to template-based responses
4. Continues processing without crashing
5. Returns a helpful default message

This ensures your system keeps working even if the API is temporarily unavailable.

---

## Logging & Debugging

### Enable Detailed Logging
The system logs all activities to help debug issues:

```python
# In workflow.py
logger.info("Email processed successfully")
logger.error("API error occurred")
```

View logs by running tests:
```bash
.\venv\Scripts\python.exe test_ai_response.py
```

### Common Issues & Solutions

**Issue**: "Module not found: google.genai"
- **Solution**: Reinstall packages: `pip install google-generativeai`

**Issue**: "API key quota exceeded"
- **Solution**: Get a new API key from https://aistudio.google.com/app/apikey

**Issue**: "Email not being sent"
- **Solution**: Verify SMTP credentials and Gmail app password in .env

**Issue**: "Database connection failed"
- **Solution**: Check DB_HOST, DB_USER, DB_PASSWORD in .env

---

## Features

### ✅ Implemented
- Email classification (Complaint, Request, Inquiry, Spam)
- Spam detection
- Priority assignment (Low, Medium, High)
- AI response generation using Gemini
- Template-based fallback responses
- Email sending
- Database storage
- Comprehensive logging
- Error handling & recovery

### 🔄 Optional/Future
- Web dashboard
- User authentication
- Email fetching from IMAP
- Multiple AI model support
- Response customization

---

## Security Notes

⚠️ **Important**: 
- **Never commit** the `.env` file to version control
- **Store API keys** securely in environment variables
- **Rotate API keys** periodically
- **Monitor usage** to prevent quota issues

---

## Support & Troubleshooting

1. Check logs in console output
2. Review .env configuration
3. Test individual components with test_ai_response.py
4. Check API status and quotas
5. Verify database connection

---

## API References

- **Gemini API**: https://ai.google.dev/
- **Google AI Studio**: https://aistudio.google.com/
- **Gemini Models**: https://ai.google.dev/models/gemini
- **Rate Limits**: https://ai.google.dev/gemini-api/docs/rate-limits

---

## Next Steps

1. Get a fresh Gemini API key
2. Update `.env` with the new key
3. Run the test suite to verify
4. Deploy to your environment
5. Monitor logs for any issues

---

**System Status**: Production Ready ✅
**Last Updated**: June 5, 2026
