import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"

# Load trained pipelines (includes preprocess.clean_text)
category_model = joblib.load(MODELS_DIR / "category_model.pkl")
priority_model = joblib.load(MODELS_DIR / "priority_model.pkl")


def get_suggested_action(category: str, priority: str, confidence: float) -> str:
    if confidence < 45.0:
        return "Low confidence prediction — Route to manual triage queue."

    cat = category.lower()
    pri = priority.lower()

    if cat == "spam":
        return "Move to Spam folder & block sender if repeated."
    if cat == "promotions":
        return "Archive under Promotions tab; no immediate action needed."
    if cat == "finance" and pri == "high":
        return "Verify transaction/invoice immediately & notify Finance."
    if cat == "support" and pri == "high":
        return "Escalate to L2 Support & acknowledge customer within 1 hour."
    if cat == "work" and pri == "high":
        return "Prioritize on today's task board & reply within 2 hours."
    if pri == "high":
        return "Flag as Urgent and handle today."
    if pri == "medium":
        return "Schedule response within 24 hours."
    return "Add to regular inbox reading list."


def analyze_email(email_text: str) -> dict:
    if not email_text or not email_text.strip():
        return {"error": "Email text cannot be empty."}

    # Category prediction + confidence
    cat_pred = category_model.predict([email_text])[0]
    cat_probs = category_model.predict_proba([email_text])[0]
    cat_conf = round(float(max(cat_probs)) * 100, 2)

    # Priority prediction + confidence
    pri_pred = priority_model.predict([email_text])[0]
    pri_probs = priority_model.predict_proba([email_text])[0]
    pri_conf = round(float(max(pri_probs)) * 100, 2)

    overall_conf = round((cat_conf + pri_conf) / 2, 2)
    action = get_suggested_action(cat_pred, pri_pred, overall_conf)

    return {
        "category": cat_pred,
        "category_confidence": cat_conf,
        "priority": pri_pred,
        "priority_confidence": pri_conf,
        "overall_confidence": overall_conf,
        "needs_review": overall_conf < 45.0,
        "suggested_action": action,
    }


# Quick test
if __name__ == "__main__":
    sample_email = "Alert: A transaction of $1,250.00 was debited from your account. Verify immediately."
    print(analyze_email(sample_email))