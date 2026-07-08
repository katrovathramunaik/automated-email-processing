def generate_response(category, text):
    """
    Generate context-aware responses based on email category and content.
    
    Args:
        category (str): Email category (Complaint, Request, Inquiry, Spam)
        text (str): Email text content (lowercase)
        
    Returns:
        str: Generated response message
    """
    
    text_lower = text.lower() if isinstance(text, str) else ""

    if category == "Complaint":
        
        # Refund complaints
        if "refund" in text_lower or "money back" in text_lower:
            return "We sincerely apologize for your dissatisfaction. Your refund request has been prioritized and will be processed within 5-7 business days. Thank you for your patience."

        # Damage/Quality complaints
        elif "damage" in text_lower or "broken" in text_lower or "defective" in text_lower:
            return "We are sorry to hear your product arrived damaged. We will send you a replacement immediately at no cost. Please reply with photos for our records."

        # Delivery delays
        elif "delay" in text_lower or "late" in text_lower or "shipping" in text_lower:
            return "We sincerely apologize for the shipping delay. We are investigating the issue with our carrier and will expedite your order. You will receive an update within 24 hours."

        # Poor quality
        elif "quality" in text_lower or "poor" in text_lower or "bad" in text_lower:
            return "We regret your experience with our product quality. Your feedback is important and helps us improve. Please contact us for a replacement or refund."

        # Delivery issues
        elif "delivery" in text_lower or "not arrive" in text_lower:
            return "We apologize for the delivery issue. We are tracking your package with the carrier. If it doesn't arrive within 48 hours, please contact us for immediate resolution."

        # Service quality
        elif "service" in text_lower or "support" in text_lower:
            return "We are truly sorry for the service quality you experienced. Our management team will review this issue and we will follow up with you personally."

        # General complaint
        else:
            return "We sincerely apologize for the inconvenience. Your concern has been escalated to our management team and we will resolve this as quickly as possible."


    elif category == "Request":
        
        # Refund requests
        if "refund" in text_lower:
            return "Your refund request has been received and is being processed. You will receive your refund within 5-7 business days. Thank you for contacting us."

        # Password/Account help
        elif "password" in text_lower or "login" in text_lower or "account" in text_lower:
            return "You can reset your password using the 'Forgot Password' link on our login page. If you continue to have issues, please reply and we will assist you immediately."

        # Cancellation
        elif "cancel" in text_lower:
            return "Your cancellation request is being processed. You will receive a confirmation email shortly. If you have any questions, please let us know."

        # Return/Exchange
        elif "return" in text_lower or "replace" in text_lower:
            return "Your return request has been accepted. Please reply with your order number and we will arrange a pickup and replacement."

        # Update/Change
        elif "update" in text_lower or "change" in text_lower or "modify" in text_lower:
            return "We can help you with that! Please provide us with the details of what you'd like to change and we'll update your account right away."

        # Track/Delivery
        elif "track" in text_lower or "where" in text_lower:
            return "You can track your order in real-time using our tracking system. Please provide your order number if you need assistance locating it."

        # Billing
        elif "bill" in text_lower or "payment" in text_lower or "charge" in text_lower:
            return "We are reviewing your billing concern. Please reply with your order number and we will investigate this immediately."

        # General request
        else:
            return "Thank you for your request. We are processing your inquiry and will get back to you within 24 hours with assistance."


    elif category == "Inquiry":
        
        # Pricing inquiries
        if "price" in text_lower or "cost" in text_lower or "rate" in text_lower:
            return "Our pricing information is available on our website. For specific pricing details or bulk discounts, please let us know your requirements and we can provide a custom quote."

        # Product details
        elif "detail" in text_lower or "feature" in text_lower or "specification" in text_lower:
            return "We will provide you with detailed product information shortly. Please let us know if you need specific details about any feature."

        # Services/Plans
        elif "plan" in text_lower or "service" in text_lower or "offer" in text_lower:
            return "We offer several plans tailored to different needs. Visit our services page or reply with your specific requirements and we can recommend the best option for you."

        # Shipping/Delivery
        elif "shipping" in text_lower or "delivery" in text_lower or "how long" in text_lower:
            return "Standard shipping takes 5-7 business days. We also offer expedited shipping options. Visit our shipping page or let us know which option you prefer."

        # Payment methods
        elif "payment" in text_lower or "accept" in text_lower:
            return "We accept all major credit cards, PayPal, and bank transfers. Is there a specific payment method you'd like to use?"

        # Policy questions
        elif "policy" in text_lower or "return" in text_lower or "warranty" in text_lower:
            return "You can find our complete policies on our website. For specific questions, please reply and we'll explain in detail."

        # Availability
        elif "available" in text_lower or "stock" in text_lower or "have you" in text_lower:
            return "Please let us know which product you're interested in and we'll check availability and get back to you immediately."

        # General inquiry
        else:
            return "Thank you for your inquiry! We'll provide you with the information you need as soon as possible."


    else:
        # Spam or unknown
        return "Thank you for your message. If this is not spam, please reply and we'll be happy to assist you."