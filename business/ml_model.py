import logging
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Enhanced and expanded training data with more diverse examples
texts = [
    # COMPLAINT - Problems, issues, dissatisfaction (30+ examples)
    "I am unhappy with your service",
    "My order is damaged",
    "This service is terrible",
    "My product is defective",
    "I want to file a complaint",
    "The support team is very bad",
    "My delivery is late",
    "I received a broken item",
    "Very poor service experience",
    "The quality is very poor",
    "I want to return this item",
    "This is not what I ordered",
    "I am not satisfied with the quality",
    "The product stopped working",
    "I am frustrated with this service",
    "The worst experience ever",
    "The package was damaged in transit",
    "This is not as described",
    "I want my money back",
    "The item is broken",
    "This is unacceptable",
    "Poor quality product",
    "I am very disappointed",
    "The service is awful",
    "I need to report an issue",
    "The product is faulty",
    "This is worse than expected",
    "The item arrived damaged and broken",
    "Your service is unacceptable",
    "I will never buy from here again",
    
    # REQUEST - Action needed, help wanted (30+ examples)
    "I want a refund",
    "Please help me reset my password",
    "I need support for my account",
    "Please process my refund",
    "Can you assist me with my order",
    "I need help with login",
    "Please update my order",
    "I want to change my address",
    "Can you help me with cancellation",
    "Please resend my order",
    "I need to cancel my order",
    "Can you modify my delivery address",
    "Please help me recover my account",
    "I want to change my order",
    "Can you help me with my subscription",
    "Please pause my account",
    "I need to update my payment method",
    "Can you help me unsubscribe",
    "Please help me restore my password",
    "I want to cancel my subscription",
    "Can you refund my payment",
    "Please help me with my account access",
    "I need assistance with my order issue",
    "Can you help me expedite shipping",
    "Please help me track my order",
    "I want to request a replacement",
    "Can you help modify my purchase",
    "Please help me with billing",
    "I need to update my profile information",
    "Can you assist with my return",
    
    # INQUIRY - Questions, information seeking (35+ examples)
    "What are your pricing plans",
    "Can you give more details",
    "I need information about the product",
    "Please explain this feature",
    "Tell me more about your services",
    "What services do you offer",
    "Can you share product details",
    "How much does the premium plan cost",
    "What is the cost of your service",
    "Do you have pricing information",
    "Can you tell me about your plans",
    "What is included in the package",
    "How much would this cost",
    "What are the rates",
    "Do you offer discounts",
    "What are the features",
    "How does this work",
    "Can you provide more information",
    "What options are available",
    "Are there any discounts available",
    "What is the warranty period",
    "How long does shipping take",
    "What payment methods do you accept",
    "What is your return policy",
    "Can you tell me the shipping cost",
    "What colors are available",
    "What sizes do you have",
    "Are there any special offers",
    "What is the refund policy",
    "Do you offer free shipping",
    "How can I track my order",
    "What customer support do you provide",
    "Is this product available",
    "Can you compare these products",
    "What is the shipping address",
    
    # SPAM - Suspicious, promotional, scams (30+ examples)
    "Congratulations you won money",
    "You have won a lottery",
    "Click this link to win prize",
    "Earn money quickly online",
    "Claim your free reward now",
    "Limited time offer buy now",
    "Huge discount available",
    "Special deal just for you",
    "Act now before it is too late",
    "Exclusive offer for you",
    "You are selected as a winner",
    "Verify your account immediately",
    "Confirm your identity now",
    "Update your information urgently",
    "Suspicious activity detected",
    "Click here to claim reward",
    "Free money waiting for you",
    "Investment opportunity",
    "Work from home and earn",
    "Get rich quick scheme",
    "Unbelievable offer",
    "Do not miss this chance",
    "Act fast only for today",
    "You have been chosen",
    "Final warning verify account",
    "Extraordinary opportunity",
    "Risk-free investment",
    "Guaranteed returns",
    "Too good to be true offer",
    "Unlock exclusive access",
    "Premium membership free trial",
    "Download this now"
]

labels = [
    # Complaint labels - 30 total
    "Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint",
    "Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint",
    "Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint","Complaint",
    
    # Request labels - 30 total
    "Request","Request","Request","Request","Request","Request","Request","Request","Request","Request",
    "Request","Request","Request","Request","Request","Request","Request","Request","Request","Request",
    "Request","Request","Request","Request","Request","Request","Request","Request","Request","Request",
    
    # Inquiry labels - 35 total
    "Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry",
    "Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry",
    "Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry","Inquiry",
    "Inquiry","Inquiry","Inquiry","Inquiry","Inquiry",
    
    # Spam labels - 32 total
    "Spam","Spam","Spam","Spam","Spam","Spam","Spam","Spam",
    "Spam","Spam","Spam","Spam","Spam","Spam","Spam","Spam",
    "Spam","Spam","Spam","Spam","Spam","Spam","Spam","Spam","Spam",
    "Spam","Spam","Spam","Spam","Spam","Spam","Spam"
]

# Create multiple vectorizers and models for ensemble approach
vectorizer = TfidfVectorizer(
    stop_words='english',
    ngram_range=(1, 3),  # Use unigrams, bigrams, and trigrams
    max_features=200,    # Limit features for efficiency
    min_df=1,
    max_df=0.9
)

X = vectorizer.fit_transform(texts)

# Train multiple models for ensemble
lr_model = LogisticRegression(max_iter=300, random_state=42)
lr_model.fit(X, labels)

rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
rf_model.fit(X, labels)

svm_model = SVC(kernel='rbf', probability=True, random_state=42)
svm_model.fit(X, labels)

logger.info("ML Model trained successfully with 127 examples and 3 ensemble classifiers")


def predict_category(text, return_confidence=False):
    """
    Predict email category with confidence scoring.
    
    Args:
        text (str): Email text to classify
        return_confidence (bool): Return confidence score
        
    Returns:
        str: Predicted category (Complaint, Request, Inquiry, Spam)
        tuple: (category, confidence) if return_confidence=True
    """
    
    if not text or not text.strip():
        return ("Inquiry", 0.5) if return_confidence else "Inquiry"
    
    try:
        vec = vectorizer.transform([text])
        
        # Get predictions from all three models
        lr_pred = lr_model.predict(vec)[0]
        rf_pred = rf_model.predict(vec)[0]
        svm_pred = svm_model.predict(vec)[0]
        
        # Get probabilities for confidence scoring
        lr_proba = lr_model.predict_proba(vec)[0]
        rf_proba = rf_model.predict_proba(vec)[0]
        svm_proba = svm_model.predict_proba(vec)[0]
        
        # Ensemble prediction: majority vote
        predictions = [lr_pred, rf_pred, svm_pred]
        class_counts = {}
        for pred in predictions:
            class_counts[pred] = class_counts.get(pred, 0) + 1
        
        # Get the most voted prediction
        ensemble_pred = max(class_counts, key=class_counts.get)
        
        # Calculate confidence as average of max probabilities from all models
        max_probas = [
            max(lr_proba),
            max(rf_proba),
            max(svm_proba)
        ]
        confidence = np.mean(max_probas)
        
        logger.debug(f"Classification: {ensemble_pred}, Confidence: {confidence:.2f}")
        
        if return_confidence:
            return (ensemble_pred, confidence)
        return ensemble_pred
        
    except Exception as e:
        logger.error(f"Classification error: {str(e)}")
        return ("Inquiry", 0.5) if return_confidence else "Inquiry"


def predict_with_confidence(text):
    """Get category prediction with confidence score."""
    return predict_category(text, return_confidence=True)