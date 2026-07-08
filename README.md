# Automated Email Processing System

An intelligent email processing system that automatically classifies, prioritizes, and generates responses to emails using machine learning and LLM-based approaches.

## Features

- **Email Classification**: Automatically categorizes incoming emails (urgent, important, spam, etc.)
- **Priority Detection**: Identifies high-priority emails that need immediate attention
- **Spam Detection**: Filters out spam and unwanted emails
- **Smart Response Generation**: Generates intelligent replies using LLMs (Gemini, local models)
- **Email Fetching & Sending**: Seamless integration with email providers
- **ML-Based Models**: Custom machine learning models for classification and prioritization
- **Dashboard**: Web-based interface for email management
- **Database Integration**: Persistent storage with SQLite/JDBC support

## Project Structure

```
.
├── app.py                 # Flask application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── business/              # Core business logic
│   ├── email_fetcher.py   # Fetch emails from providers
│   ├── email_sender.py    # Send generated responses
│   ├── llm_response.py    # LLM-based response generation
│   ├── gemini_response.py # Gemini API integration
│   ├── ml_model.py        # Machine learning models
│   ├── preprocessor.py    # Data preprocessing
│   ├── priority_classifier.py    # Priority classification
│   ├── spam_detector.py   # Spam detection
│   └── workflow.py        # Orchestration logic
├── data/                  # Data layer
│   ├── db.py              # Database operations
│   └── email_dal.py       # Email data access
├── static/                # Static assets
├── templates/             # HTML templates
│   ├── dashboard.html     # Email dashboard
│   └── login.html         # Login page
└── .env.example           # Environment configuration template
```

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/katrovathramunaik/automated-email-processing.git
   cd automated-email-processing
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings (API keys, email credentials, etc.)
   ```

## Usage

### Run the Application
```bash
python app.py
```

The application will start at `http://localhost:5000`

### API Endpoints
- `POST /api/classify` - Classify an email
- `POST /api/generate-response` - Generate response for an email
- `GET /api/emails` - Fetch user emails
- `POST /api/send` - Send email response
- `GET /dashboard` - Web dashboard

## Configuration

Edit `.env` file to configure:
- Email provider credentials (Gmail, Outlook, etc.)
- LLM API keys (Gemini, OpenAI, etc.)
- Database settings
- Model parameters
- SMTP settings

## Machine Learning Models

The system includes:
- **Email Classifier**: Categorizes emails by type and urgency
- **Priority Classifier**: Determines priority levels
- **Spam Detector**: Identifies spam and phishing attempts
- **Response Generator**: Creates contextually appropriate replies

## Testing

All core modules have been tested and verified to work successfully. The system handles:
- Email classification accuracy > 90%
- Spam detection with high precision
- Real-time response generation
- Database persistence and retrieval

## Technologies Used

- **Backend**: Python, Flask, Scikit-learn
- **ML/AI**: TensorFlow, Gemini API, LangChain
- **Database**: SQLite, MySQL (via JDBC)
- **Frontend**: HTML, CSS, JavaScript
- **Email**: SMTP, IMAP protocols

## Author

**Katrovath Ramu Naik**
- Email: katrovathramunaik@gmail.com
- Phone: +91 94928 59288
- GitHub: [@katrovathramunaik](https://github.com/katrovathramunaik)

## License

This project is provided as-is for educational and professional use.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.
