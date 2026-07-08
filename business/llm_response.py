from openai import OpenAI
from config import RESPONSE_TIMEOUT
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize OpenAI client with API key from environment variable
client = OpenAI(api_key="sk-YOUR-API-KEY-HERE")  # Use environment variable for API key


def generate_ai_response(email_text):
    """
    Generate an intelligent response using OpenAI API.
    NOTE: This is currently not in use. Gemini API is preferred.
    
    Args:
        email_text (str): Customer email content
        
    Returns:
        str: Generated AI response
    """
    
    if not email_text or not email_text.strip():
        logger.warning("Empty email text provided")
        return "Thank you for contacting us. Our support team will reply shortly."

    try:
        prompt = f"""
        You are an intelligent customer support assistant.
        Generate a professional and courteous email reply for this customer email:
        
        {email_text}
        """

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional customer support assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )

        if response and response.choices:
            return response.choices[0].message.content.strip()
        else:
            logger.warning("Empty response from OpenAI API")
            return "Thank you for contacting us. Our support team will reply shortly."
            
    except Exception as e:
        logger.error(f"OpenAI API Error: {type(e).__name__} - {str(e)}")
        return "Thank you for contacting us. Our support team will reply shortly."