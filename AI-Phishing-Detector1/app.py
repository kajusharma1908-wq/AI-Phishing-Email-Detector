from flask import Flask, render_template, request

app = Flask(__name__)

phishing_keywords = [
    "verify",
    "password",
    "urgent",
    "click here",
    "bank",
    "otp",
    "login",
    "winner",
    "prize",
    "free",
    "account suspended"
]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    color = ""
    confidence = 0
    risk = ""
    reason = ""

    if request.method == "POST":
        email = request.form["email"].lower()

        score = 0

        for word in phishing_keywords:
            if word in email:
                score += 1

        if "http://" in email or "https://" in email:
            score += 2

        confidence = min(score * 20, 100)

        if score >= 4:
            result = "⚠️ PHISHING EMAIL DETECTED"
            color = "red"
            risk = "High Risk"
            reason = "Multiple phishing keywords and suspicious links found."

        elif score >= 2:
            result = "⚠️ SUSPICIOUS EMAIL"
            color = "orange"
            risk = "Medium Risk"
            reason = "Some phishing indicators detected."

        else:
            result = "✅ SAFE EMAIL"
            color = "green"
            risk = "Low Risk"
            reason = "No major phishing indicators found."

    return render_template(
        "index.html",
        result=result,
        color=color,
        confidence=confidence,
        risk=risk,
        reason=reason
    )

if __name__ == "__main__":
    app.run(debug=True)