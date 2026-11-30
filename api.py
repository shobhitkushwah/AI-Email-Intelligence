from flask import Flask, request, jsonify
from predictor import analyze_email

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "AI Email Intelligence API",
        "status": "running",
        "endpoints": {
            "POST /predict": "Classify a single email",
            "POST /predict/batch": "Classify multiple emails at once"
        }
    })


@app.route("/predict", methods=["POST"])
def predict_single():
    data = request.get_json(silent=True) or {}
    email_text = data.get("text", "")

    if not email_text or not str(email_text).strip():
        return jsonify({"error": "Missing or empty 'text' field in JSON payload."}), 400

    result = analyze_email(str(email_text))
    return jsonify(result), 200


@app.route("/predict/batch", methods=["POST"])
def predict_batch():
    data = request.get_json(silent=True) or {}
    emails = data.get("emails", [])

    if not isinstance(emails, list) or len(emails) == 0:
        return jsonify({"error": "Provide a non-empty list under 'emails'."}), 400

    results = [analyze_email(str(text)) for text in emails]
    return jsonify({
        "total_processed": len(results),
        "results": results
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)