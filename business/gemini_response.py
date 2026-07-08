from google import genai
from config import GEMINI_API_KEY, AI_MODEL, RESPONSE_TIMEOUT
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_ai_response(email_content):
    """
    Generate an intelligent AI response for customer emails using Gemini API.
    
    Args:
        email_content (str): The customer's email text
        
    Returns:
        str: Generated professional response
    """
    
    if not email_content or not email_content.strip():
        logger.warning("Empty email content provided")
        return "Thank you for contacting us. Our support team will reply shortly."
    
    try:
        prompt = f"""You are a professional customer support specialist. 
Generate a courteous, helpful, and professional email response to the following customer email.
Keep the response concise (2-3 sentences) and solution-focused.

Customer Email:
{email_content}

Your Response:"""

        response = client.models.generate_content(
            model=AI_MODEL,
            contents=prompt
        )

        if response and response.text:
            return response.text.strip()
        else:
            logger.warning("Empty response from Gemini API")
            return "Thank you for contacting us. Our support team will reply shortly."

    except Exception as e:
        logger.error(f"Gemini API Error: {type(e).__name__} - {str(e)}")
        return "Thank you for contacting us. Our support team will reply shortly."