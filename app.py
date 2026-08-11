from flask import Flask, render_template, request, jsonify
import sqlite3
import re
import os
from datetime import datetime
from urllib.parse import urlparse

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


app = Flask(__name__)

DATABASE = "database.db"


# ============================================================
# OPENAI SETUP
# ============================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if OPENAI_API_KEY and OpenAI:
    try:
        client = OpenAI(api_key=OPENAI_API_KEY)
        print("OPENAI_API_KEY: FOUND")
    except Exception as e:
        client = None
        print("OpenAI setup error:", e)
else:
    client = None
    print("OPENAI_API_KEY: NOT FOUND")


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

def initialize_database():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_text TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            scam_pattern TEXT,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# ============================================================
# SCAM DETECTION
# ============================================================

def detect_scam(job_text):

    text = job_text.lower()

    risk_score = 0
    red_flags = []

    # --------------------------------------------------------
    # PAYMENT RELATED
    # --------------------------------------------------------

    if "registration fee" in text:
        risk_score += 30
        red_flags.append("Registration fee requested")

    if "security deposit" in text:
        risk_score += 25
        red_flags.append("Security deposit requested")

    if "processing fee" in text:
        risk_score += 25
        red_flags.append("Processing fee requested")

    if "training fee" in text:
        risk_score += 20
        red_flags.append("Training fee requested")

    if "payment" in text or "pay" in text:
        risk_score += 20
        red_flags.append("Payment requested")

    # --------------------------------------------------------
    # PERSONAL INFORMATION
    # --------------------------------------------------------

    if (
        "bank details" in text
        or "bank account" in text
        or "account number" in text
    ):
        risk_score += 25
        red_flags.append("Bank details requested")

    if "otp" in text:
        risk_score += 30
        red_flags.append("OTP requested")

    if "aadhaar" in text or "aadhar" in text:
        risk_score += 15
        red_flags.append("Aadhaar information requested")

    if "pan card" in text or "pan number" in text:
        risk_score += 15
        red_flags.append("PAN information requested")

    # --------------------------------------------------------
    # URGENCY
    # --------------------------------------------------------

    urgency_words = [
        "urgent",
        "immediately",
        "today only",
        "limited time",
        "act now",
        "within 24 hours",
        "confirm today"
    ]

    if any(word in text for word in urgency_words):
        risk_score += 10
        red_flags.append("Urgency or pressure detected")

    # --------------------------------------------------------
    # OFF PLATFORM COMMUNICATION
    # --------------------------------------------------------

    if (
        "whatsapp" in text
        or "telegram" in text
        or "dm me" in text
        or "direct message" in text
    ):
        risk_score += 10
        red_flags.append("Off-platform communication detected")

    # --------------------------------------------------------
    # GUARANTEED JOB
    # --------------------------------------------------------

    if (
        "guaranteed job" in text
        or "100% job" in text
        or "job guaranteed" in text
    ):
        risk_score += 15
        red_flags.append("Guaranteed job claim")

    # --------------------------------------------------------
    # HIGH SALARY + NO EXPERIENCE
    # --------------------------------------------------------

    high_salary = (
        "₹50,000" in job_text
        or "₹50000" in job_text
        or "50000 per month" in text
        or "50,000 per month" in text
    )

    if "no experience" in text and high_salary:
        risk_score += 15
        red_flags.append(
            "High salary with no experience requirement"
        )

    # --------------------------------------------------------
    # URL ANALYSIS
    # --------------------------------------------------------

    urls = re.findall(
        r'https?://[^\s<>"\]]+',
        job_text
    )

    suspicious_extensions = [
        ".xyz",
        ".top",
        ".click",
        ".buzz",
        ".tk",
        ".ml",
        ".ga",
        ".cf"
    ]

    suspicious_keywords = [
        "payment",
        "registration",
        "selection",
        "verify",
        "claim",
        "reward",
        "urgent"
    ]

    for url in urls:

        clean_url = url.rstrip(".,)]")
        lower_url = clean_url.lower()

        if any(
            extension in lower_url
            for extension in suspicious_extensions
        ):
            risk_score += 15
            red_flags.append(
                "Potentially suspicious domain extension detected"
            )
            break

    for url in urls:

        clean_url = url.rstrip(".,)]")
        lower_url = clean_url.lower()

        if any(
            keyword in lower_url
            for keyword in suspicious_keywords
        ):
            risk_score += 10
            red_flags.append(
                "Suspicious URL keywords detected"
            )
            break

    # Remove duplicate red flags
    red_flags = list(dict.fromkeys(red_flags))

    # Maximum score
    risk_score = min(risk_score, 100)

    # Risk level
    if risk_score >= 61:
        risk_level = "HIGH"

    elif risk_score >= 31:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return risk_score, risk_level, red_flags


# ============================================================
# SCAM PATTERN
# ============================================================

def get_scam_pattern(risk_score):

    if risk_score >= 61:
        return "High-risk recruitment scam indicators"

    elif risk_score >= 31:
        return "Potentially suspicious recruitment pattern"

    else:
        return "No major scam indicators detected"


# ============================================================
# SAFETY ADVICE
# ============================================================

def get_safety_advice(red_flags):

    advice = []

    if (
        "Registration fee requested" in red_flags
        or "Payment requested" in red_flags
        or "Processing fee requested" in red_flags
        or "Training fee requested" in red_flags
    ):
        advice.append(
            "Never pay registration, processing or recruitment fees."
        )

    if (
        "Bank details requested" in red_flags
        or "OTP requested" in red_flags
    ):
        advice.append(
            "Never share OTP or banking credentials."
        )

    if (
        "Aadhaar information requested" in red_flags
        or "PAN information requested" in red_flags
    ):
        advice.append(
            "Avoid sharing sensitive identity documents until the employer is verified."
        )

    if "Urgency or pressure detected" in red_flags:
        advice.append(
            "Do not make decisions under pressure. Take time to verify the opportunity."
        )

    if "Off-platform communication detected" in red_flags:
        advice.append(
            "Verify the recruiter using the company's official contact details."
        )

    if (
        "Potentially suspicious domain extension detected"
        in red_flags
        or "Suspicious URL keywords detected"
        in red_flags
    ):
        advice.append(
            "Avoid suspicious links and verify the website independently."
        )

    advice.append(
        "Verify the company through its official website."
    )

    return list(dict.fromkeys(advice))


# ============================================================
# COMPANY VERIFICATION
# ============================================================

def verify_company(job_text):

    urls = re.findall(
        r'https?://[^\s<>"\]]+',
        job_text
    )

    # No URL
    if not urls:

        return {
            "status": "NEEDS VERIFICATION",
            "company": "Company not identified",
            "website": "No official website detected",
            "message": (
                "No company website was found in the submitted content."
            ),
            "checks": [
                "Company identity could not be confirmed.",
                "Official company website was not provided.",
                "Verify the recruiter independently.",
                "Do not share sensitive information."
            ]
        }

    url = urls[0].rstrip(".,)]")

    try:
        parsed = urlparse(url)

        domain = parsed.netloc.lower()

        domain = domain.replace("www.", "")

    except Exception:
        domain = ""

    suspicious_extensions = [
        ".xyz",
        ".top",
        ".click",
        ".buzz",
        ".tk",
        ".ml",
        ".ga",
        ".cf"
    ]

    suspicious_keywords = [
        "payment",
        "registration",
        "selection",
        "claim",
        "reward",
        "urgent"
    ]

    suspicious_extension = any(
        domain.endswith(extension)
        for extension in suspicious_extensions
    )

    suspicious_keyword = any(
        keyword in url.lower()
        for keyword in suspicious_keywords
    )

    checks = [
        f"Detected domain: {domain}"
    ]

    if suspicious_extension:

        checks.append(
            "Suspicious domain extension detected."
        )

    else:

        checks.append(
            "No commonly flagged domain extension detected."
        )

    if suspicious_keyword:

        checks.append(
            "URL contains recruitment/payment-related keywords."
        )

    else:

        checks.append(
            "No obvious recruitment/payment keyword detected in URL."
        )

    checks.extend([
        "Verify the domain through an independent search.",
        "Check whether the recruiter uses an official company email.",
        "Never pay recruitment or registration fees."
    ])

    if suspicious_extension or suspicious_keyword:

        status = "SUSPICIOUS"

        message = (
            "The submitted URL contains signals "
            "that require additional verification."
        )

    else:

        status = "NEEDS VERIFICATION"

        message = (
            "The URL does not show obvious automated red flags, "
            "but the employer still needs independent verification."
        )

    return {
        "status": status,
        "company": domain if domain else "Unknown",
        "website": url,
        "message": message,
        "checks": checks
    }


# ============================================================
# AI ANALYSIS
# ============================================================

def ai_analysis(job_text):

    if not client:

        return {
            "available": False,
            "assessment": "AI unavailable",
            "explanation": (
                "AI analysis could not be completed because "
                "the OpenAI API is unavailable."
            ),
            "recommendation": (
                "Use the rule-based result and independently verify the employer."
            ),
            "confidence": "Unavailable"
        }

    prompt = f"""
You are a recruitment scam detection assistant.

Analyze the following job posting or recruiter message.

Identify:
1. Scam categories
2. Why it is suspicious or safe
3. Practical safety recommendation
4. Confidence level

Do not claim that something is definitely a scam unless there is
clear evidence. Use cautious language.

Return exactly in this format:

ASSESSMENT:
...

EXPLANATION:
...

RECOMMENDATION:
...

CONFIDENCE:
High / Medium / Low

JOB CONTENT:
{job_text}
"""

    try:

        response = client.responses.create(
            model="gpt-4o-mini",
            input=prompt,
            max_output_tokens=500
        )

        output = response.output_text.strip()

        assessment = "AI analysis completed"

        explanation = output

        recommendation = (
            "Verify the employer independently before taking action."
        )

        confidence = "Medium"

        assessment_match = re.search(
            r"ASSESSMENT:\s*(.*?)(?=\nEXPLANATION:|\Z)",
            output,
            re.IGNORECASE | re.DOTALL
        )

        explanation_match = re.search(
            r"EXPLANATION:\s*(.*?)(?=\nRECOMMENDATION:|\Z)",
            output,
            re.IGNORECASE | re.DOTALL
        )

        recommendation_match = re.search(
            r"RECOMMENDATION:\s*(.*?)(?=\nCONFIDENCE:|\Z)",
            output,
            re.IGNORECASE | re.DOTALL
        )

        confidence_match = re.search(
            r"CONFIDENCE:\s*(High|Medium|Low)",
            output,
            re.IGNORECASE
        )

        if assessment_match:

            assessment = assessment_match.group(1).strip()

        if explanation_match:

            explanation = explanation_match.group(1).strip()

        if recommendation_match:

            recommendation = recommendation_match.group(1).strip()

        if confidence_match:

            confidence = confidence_match.group(1).capitalize()

        return {
            "available": True,
            "assessment": assessment,
            "explanation": explanation,
            "recommendation": recommendation,
            "confidence": confidence
        }

    except Exception as error:

        print("\n!!!!!!!! AI ERROR !!!!!!!!")

        print(type(error).__name__)

        print(str(error))

        print("!!!!!!!!!!!!!!!!!!!!!!!!!!\n")

        return {
            "available": False,
            "assessment": "AI unavailable",
            "explanation": (
                "AI analysis failed. Please check the Flask terminal "
                "for the exact error."
            ),
            "recommendation": (
                "Use the rule-based result and independently verify the employer."
            ),
            "confidence": "Unavailable"
        }


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    return render_template("index.html")


# ============================================================
# ANALYZE JOB
# ============================================================

@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json(silent=True) or {}

    job_text = data.get(
        "job_text",
        ""
    ).strip()

    if not job_text:

        return jsonify({
            "success": False,
            "message": "Please provide a job description."
        }), 400

    if len(job_text) > 5000:

        return jsonify({
            "success": False,
            "message": "Input must be below 5000 characters."
        }), 400

    # Rule based analysis
    risk_score, risk_level, red_flags = detect_scam(
        job_text
    )

    scam_pattern = get_scam_pattern(
        risk_score
    )

    safety_advice = get_safety_advice(
        red_flags
    )

    # Company verification
    company_verification = verify_company(
        job_text
    )

    # AI analysis
    ai = ai_analysis(
        job_text
    )

    # Save result
    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO analyses
        (
            job_text,
            risk_score,
            risk_level,
            scam_pattern,
            created_at
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            job_text,
            risk_score,
            risk_level,
            scam_pattern,
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    connection.commit()

    connection.close()

    return jsonify({
        "success": True,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "scam_pattern": scam_pattern,
        "red_flags": red_flags,
        "safety_advice": safety_advice,
        "ai": ai,
        "company_verification": company_verification
    })


# ============================================================
# HISTORY
# ============================================================

@app.route("/history", methods=["GET"])
def history():

    connection = get_db_connection()

    rows = connection.execute(
        """
        SELECT
            id,
            risk_score,
            risk_level,
            scam_pattern,
            created_at
        FROM analyses
        ORDER BY id DESC
        """
    ).fetchall()

    connection.close()

    analyses = []

    for row in rows:

        analyses.append({
            "id": row["id"],
            "risk_score": row["risk_score"],
            "risk_level": row["risk_level"],
            "scam_pattern": row["scam_pattern"],
            "created_at": row["created_at"]
        })

    return jsonify({
        "success": True,
        "analyses": analyses
    })


# ============================================================
# DELETE SINGLE ANALYSIS
# ============================================================

@app.route(
    "/delete-analysis/<int:analysis_id>",
    methods=["DELETE"]
)
def delete_analysis(analysis_id):

    connection = get_db_connection()

    cursor = connection.execute(
        "DELETE FROM analyses WHERE id = ?",
        (analysis_id,)
    )

    connection.commit()

    connection.close()

    if cursor.rowcount == 0:

        return jsonify({
            "success": False,
            "message": "Analysis not found."
        }), 404

    return jsonify({
        "success": True,
        "message": "Analysis deleted."
    })


# ============================================================
# CLEAR ALL HISTORY
# ============================================================

@app.route(
    "/clear-history",
    methods=["DELETE"]
)
def clear_history():

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM analyses"
    )

    connection.commit()

    connection.close()

    return jsonify({
        "success": True,
        "message": "Analysis history cleared."
    })


# ============================================================
# START FLASK
# ============================================================

if __name__ == "__main__":

    initialize_database()

    app.run(
        debug=True
    )