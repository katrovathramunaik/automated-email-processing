#!/usr/bin/env python3
"""
Test script for AI response generation system.
This verifies that the email processing workflow works correctly.
"""

import sys
import logging
from business.workflow import process_email
from business.gemini_response import generate_ai_response

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)

def test_ai_response():
    """Test the AI response generation function."""
    print("\n" + "="*60)
    print("TEST 1: AI Response Generation")
    print("="*60)
    
    test_email = "I ordered a laptop 2 weeks ago but it hasn't arrived yet. The tracking shows it's lost. Please help!"
    
    logger.info("Testing AI response generation...")
    logger.info(f"Input: {test_email}")
    
    try:
        response = generate_ai_response(test_email)
        logger.info(f"Generated Response: {response}")
        print("[SUCCESS] AI response generated successfully!")
        return True
    except Exception as e:
        logger.error(f"AI response generation failed: {str(e)}")
        print("[FAILED] AI response generation failed!")
        return False

def test_email_processing():
    """Test the complete email processing workflow."""
    print("\n" + "="*60)
    print("TEST 2: Complete Email Processing Workflow")
    print("="*60)
    
    test_cases = [
        {
            "content": "I want to return my purchase. The quality is very poor.",
            "sender": "customer1@example.com",
            "expected_category": "Complaint"
        },
        {
            "content": "Can you help me reset my password?",
            "sender": "customer2@example.com",
            "expected_category": "Request"
        },
        {
            "content": "How much does your premium plan cost?",
            "sender": "customer3@example.com",
            "expected_category": "Inquiry"
        },
        {
            "content": "You win a free prize! Click here NOW!!",
            "sender": "spammer@spam.com",
            "expected_category": "Spam"
        }
    ]
    
    results = []
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {test_case['content'][:50]}...")
        logger.info(f"Processing email: {test_case['content']}")
        
        try:
            result = process_email(test_case['content'], test_case['sender'])
            
            if 'error' in result:
                logger.error(f"Error: {result['error']}")
                results.append(False)
            else:
                logger.info(f"Category: {result['category']}")
                logger.info(f"Priority: {result['priority']}")
                logger.info(f"Response: {result['response'][:80]}...")
                
                if result['category'] == test_case['expected_category']:
                    logger.info(f"[PASS] Correctly identified as {result['category']}")
                    results.append(True)
                else:
                    logger.warning(f"[FAIL] Expected {test_case['expected_category']}, got {result['category']}")
                    results.append(False)
                    
        except Exception as e:
            logger.error(f"Processing failed: {str(e)}")
            results.append(False)
    
    return all(results)

def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("EMAIL AI RESPONSE GENERATION SYSTEM TEST SUITE")
    print("="*60)
    
    # Test 1: AI Response Generation
    test1_passed = test_ai_response()
    
    # Test 2: Email Processing Workflow
    test2_passed = test_email_processing()
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Test 1 (AI Response):          {'PASSED' if test1_passed else 'FAILED'}")
    print(f"Test 2 (Email Processing):    {'PASSED' if test2_passed else 'FAILED'}")
    
    if test1_passed and test2_passed:
        print("\n[SUCCESS] All tests passed! System is working correctly.")
        return 0
    else:
        print("\n[FAILED] Some tests failed. Check the logs above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
