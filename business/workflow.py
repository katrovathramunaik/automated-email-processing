from business.preprocessor import clean_text
from business.spam_detector import detect_spam
from business.ml_model import predict_category
from business.priority_classifier import assign_priority
from business.response_generator import generate_response
from data.db import get_connection
from business.email_sender import send_email
from business.gemini_response import generate_ai_response
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def process_email(content, sender_email=None):
    """
    Process incoming email: detect spam, classify, assign priority, and generate response.
    
    Args:
        content (str): Email content to process
        sender_email (str): Sender's email address (optional)
        
    Returns:
        dict: Processing result with category, priority, response, etc.
    """
    
    try:
        logger.info(f"Processing email from: {sender_email}")
        
        cleaned_text = clean_text(content)

        if detect_spam(cleaned_text):
            logger.info("Email detected as spam")
            category = "Spam"
            priority = "Low"
            response = "This email has been marked as spam."
            send_reply = False
            send_to_admin = False

        else:
            category = predict_category(cleaned_text)
            priority = assign_priority(category, cleaned_text)  # Pass text for keyword analysis
            logger.info(f"Email classified as: {category}, Priority: {priority}")
            
            # Generate AI response with error handling
            try:
                response = generate_ai_response(content)
                logger.info("AI response generated successfully")
            except Exception as e:
                logger.error(f"AI response generation failed: {str(e)}")
                response = generate_response(category, cleaned_text)
                logger.info("Fallback to template-based response")

            # Determine routing
            if category == "Complaint" or priority == "High":
                send_reply = False
                send_to_admin = True
                logger.info("Routing to admin for manual review")
            else:
                send_reply = True
                send_to_admin = False
                logger.info("Ready for automatic reply")


        # Save to database with error handling
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO emails(content, cleaned_text, category, priority, response) VALUES (%s,%s,%s,%s,%s)",
                (content, cleaned_text, category, priority, response)
            )

            conn.commit()
            conn.close()
            logger.info("Email successfully saved to database")

        except Exception as e:
            logger.error(f"Database error: {str(e)}")
            
        # Send automatic reply if needed
        if send_reply and sender_email:
            try:
                send_email(sender_email, "Re: Your Email", response)
                logger.info(f"Reply sent to: {sender_email}")
            except Exception as e:
                logger.error(f"Failed to send reply: {str(e)}")

        # Alert admin for complaints
        if send_to_admin:
            try:
                admin_email = "puikatrovath@gmail.com"
                send_email(
                    admin_email,
                    "ADMIN ALERT: New Complaint/High Priority Email",
                    f"From: {sender_email}\n\nCategory: {category}\nPriority: {priority}\n\nMessage:\n{content}"
                )
                logger.info("Admin notification sent")
            except Exception as e:
                logger.error(f"Failed to send admin notification: {str(e)}")

        return {
            "cleaned_text": cleaned_text,
            "category": category,
            "priority": priority,
            "response": response,
            "sent_to_admin": send_to_admin
        }
        
    except Exception as e:
        logger.error(f"Email processing failed: {str(e)}")
        return {
            "error": str(e),
            "response": "Error processing email. Please try again."
        }