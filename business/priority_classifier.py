def assign_priority(category, text=""):
    """
    Assign priority level based on category and content analysis.
    
    Args:
        category (str): Email category (Complaint, Request, Inquiry, Spam)
        text (str): Email text for additional keyword analysis
        
    Returns:
        str: Priority level (High, Medium, Low)
    """
    
    text_lower = text.lower() if isinstance(text, str) else ""
    
    # Spam always gets low priority
    if category == "Spam":
        return "Low"
    
    # Inquiry usually gets low priority
    elif category == "Inquiry":
        return "Low"
    
    # Complaint - analyze for severity
    elif category == "Complaint":
        
        # Critical/Urgent complaint indicators - HIGH PRIORITY
        urgent_keywords = [
            "urgent", "emergency", "asap", "immediately", "critical",
            "lawsuit", "legal", "police", "fraud", "scam",
            "never", "worst", "unacceptable", "rage", "furious"
        ]
        
        # High severity complaint indicators
        severe_keywords = [
            "damaged", "broken", "defective", "non-functional",
            "dangerous", "unsafe", "money missing", "unauthorized charge",
            "refused", "deny", "unfair", "ripped off"
        ]
        
        # Check for critical indicators
        for keyword in urgent_keywords:
            if keyword in text_lower:
                return "High"
        
        # Check for severe indicators (multiple occurrences or strong language)
        severe_count = sum(1 for keyword in severe_keywords if keyword in text_lower)
        if severe_count >= 2:
            return "High"
        elif severe_count == 1:
            return "High"  # Any severe issue is high priority
        
        # Multiple exclamation marks or all caps = higher priority
        if text_lower.count("!") >= 3 or (len(text_lower) > 5 and text_lower.isupper()):
            return "High"
        
        # General complaint - still high but could be medium if mild
        mild_keywords = ["slight", "small", "minor", "little", "bit"]
        if any(keyword in text_lower for keyword in mild_keywords):
            return "Medium"
        
        return "High"  # Default: all complaints are high priority
    
    # Request - analyze for urgency
    elif category == "Request":
        
        # Urgent request indicators
        urgent_keywords = [
            "urgent", "asap", "immediately", "emergency", "now", "today",
            "quickly", "hurry", "rush", "critical"
        ]
        
        if any(keyword in text_lower for keyword in urgent_keywords):
            return "High"
        
        # Refund/Money related - Medium to High
        if "refund" in text_lower or "money" in text_lower or "charge" in text_lower:
            return "Medium"
        
        # Account/Login issues - Medium priority
        if "password" in text_lower or "login" in text_lower or "account" in text_lower:
            return "Medium"
        
        # General requests - Low to Medium
        return "Medium"
    
    # Default
    return "Low"