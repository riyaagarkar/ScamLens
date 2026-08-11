# 🛡️ ScamLens

### AI-Powered Job Safety & Recruitment Scam Detection

ScamLens is a full-stack web application designed to help job seekers identify potentially fraudulent job postings, suspicious recruiter messages, and risky recruitment URLs.

The application combines **rule-based scam detection, AI-powered analysis, URL safety analysis, company verification, risk scoring, and database-backed analysis history** to help users make safer decisions before applying for a job.

---

## 🚨 Problem Statement

Online recruitment scams can target job seekers through fake job postings, fraudulent recruiters, suspicious websites, and unofficial communication channels.

Common warning signs include:

* Registration or processing fees
* Security deposits
* Requests for bank details or OTPs
* Requests for Aadhaar or PAN information
* Unrealistic salary promises
* Urgency and pressure tactics
* WhatsApp or Telegram-only communication
* Suspicious recruitment URLs

ScamLens provides a centralized platform to analyze these signals before the user takes action.

---

## 💡 Solution

The user can paste a:

* Job posting
* Recruiter message
* Recruitment URL
* Suspicious job offer

ScamLens then performs multiple layers of analysis:

```text
User Input
    ↓
Rule-Based Scam Detection
    ↓
Risk Scoring
    ↓
Red Flag Detection
    ↓
URL Safety Analysis
    ↓
Company Verification
    ↓
AI Analysis
    ↓
Safety Recommendations
    ↓
Store Analysis in SQLite
    ↓
Display Results
```

---

# ✨ Key Features

## 🔍 1. Rule-Based Scam Detection

The application detects common recruitment scam indicators using Python-based rules.

Detected patterns include:

* Registration fee requests
* Security deposit requests
* Processing fees
* Training fees
* Payment requests
* Bank details requests
* OTP requests
* Aadhaar requests
* PAN requests
* Urgency and pressure
* Guaranteed job claims
* Unrealistic salary offers
* Off-platform communication

---

## 🤖 2. AI-Powered Analysis

ScamLens integrates the **OpenAI API** to perform contextual analysis of submitted recruitment content.

The AI provides:

* Scam category identification
* Context-aware explanation
* Risk interpretation
* Practical recommendations
* Confidence level

The application also has a fallback mechanism where **rule-based analysis continues to work when AI analysis is unavailable**.

---

## 🔗 3. URL Safety Analysis

ScamLens automatically detects URLs present in the submitted content.

It checks for suspicious signals such as:

* Suspicious domain extensions
* Payment-related keywords
* Recruitment-related keywords
* Selection-related keywords
* Verification-related keywords
* Suspicious URL patterns

### Example

```text
https://example.xyz/job-selection-payment
```

The system can flag this URL for additional verification.

---

## 🏢 4. Company Verification

ScamLens extracts the domain from a submitted recruitment URL and provides a verification checklist.

The system checks:

* Detected domain
* Website URL
* Suspicious domain extension
* Recruitment/payment-related URL keywords
* Independent domain verification
* Official company email verification
* Recruitment fee warnings

> A website alone does not prove that a recruitment opportunity is legitimate. Users should independently verify the employer.

---

## 📊 5. Risk Scoring

Each submitted opportunity receives a risk score from:

```text
0 - 100
```

### 🟢 LOW RISK

```text
0 - 30
```

No major scam indicators detected.

### 🟡 MEDIUM RISK

```text
31 - 60
```

Potentially suspicious recruitment patterns detected.

### 🔴 HIGH RISK

```text
61 - 100
```

Multiple high-risk recruitment indicators detected.

---

## 🛡️ 6. Safety Recommendations

Based on detected red flags, ScamLens provides actionable safety advice.

Examples:

* Never pay recruitment or registration fees.
* Never share OTP or banking credentials.
* Avoid sharing sensitive identity documents before verification.
* Verify the recruiter through official company channels.
* Avoid suspicious recruitment links.
* Do not make decisions under pressure.

---

## 🗄️ 7. Analysis History

ScamLens stores analysis results using **SQLite**.

Users can:

* View previous analyses
* View risk scores
* View risk levels
* View scam patterns
* Delete individual analyses
* Clear complete analysis history

---

## 📈 8. Analysis Dashboard

The dashboard displays:

* Total analyses
* High-risk analyses
* Medium-risk analyses
* Low-risk analyses
* Risk distribution
* Recent analysis history

This provides users with an overview of previously analyzed recruitment opportunities.

---

# 🛠️ Technology Stack

| Layer             | Technology                 |
| ----------------- | -------------------------- |
| Frontend          | HTML5, CSS3, JavaScript    |
| Backend           | Python, Flask              |
| Database          | SQLite, SQL                |
| AI                | OpenAI API                 |
| API Communication | REST / JSON                |
| Version Control   | Git, GitHub                |
| Development       | VS Code                    |
| Environment       | Python Virtual Environment |

---

# 🏗️ Project Architecture

```text
                    ┌──────────────────────┐
                    │       User           │
                    │ Job / Message / URL  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Flask Application  │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
       Rule-Based         URL Analysis    Company Verification
       Detection
              │                │                │
              └────────────────┼────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     Risk Scoring     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     OpenAI API       │
                    │    AI Analysis       │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Safety Recommendations│
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   SQLite Database    │
                    └──────────────────────┘
```

---

# 📁 Project Structure

```text
ScamLens/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

### Local files

The following files should remain local and should **not** be uploaded to GitHub:

```text
.env
venv/
database.db
__pycache__/
```

These are excluded using `.gitignore`.

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/riyaagarkar/ScamLens.git
```

## 2. Open the Project

```bash
cd ScamLens
```

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

## 4. Activate Virtual Environment

```bash
venv\Scripts\activate
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. Configure OpenAI API

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

> Never upload your API key or `.env` file to GitHub.

## 7. Run the Application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

# 🧪 Example Analysis

### Suspicious Job Posting

```text
URGENT JOB OFFER!

You have been selected for a work from home job.

No experience required.

Salary ₹50,000 per month.

Pay a registration fee of ₹2,500 today
to confirm your selection.

Send your Aadhaar card and bank details
to the recruiter on WhatsApp.

Complete your registration here:

https://example.xyz/job-selection-payment
```

### Example Result

```text
Risk Level: HIGH

Risk Score: 100/100
```

### Detected Red Flags

```text
Registration fee requested
Payment requested
Bank details requested
Aadhaar information requested
Off-platform communication detected
High salary with no experience requirement
Suspicious domain extension
Suspicious URL keywords
```

### AI Assessment

```text
Advance Payment Scam
Personal Information Harvesting
Urgency / Pressure Tactic
Off-platform Recruitment
Unrealistic Job Offer
Suspicious Link
```

---

# 🔐 Security Considerations

ScamLens follows basic application security practices:

* API keys are stored using environment variables.
* `.env` is excluded from Git.
* User input length is validated.
* SQLite queries use parameterized statements.
* Suspicious URLs are analyzed without automatically opening them.
* Sensitive credentials are not stored in the database.

---

# 🧠 Technical Concepts Used

This project demonstrates practical implementation of:

* Python programming
* Flask web framework
* REST API development
* JSON request/response handling
* JavaScript asynchronous requests
* `fetch()` API
* SQL database operations
* SQLite
* Regular expressions
* URL parsing
* Rule-based classification
* Risk scoring
* AI API integration
* Environment variables
* Git and GitHub

---

# 🎯 Learning Outcomes

Through this project, I gained practical experience in:

1. Building a full-stack web application.
2. Connecting a JavaScript frontend with a Flask backend.
3. Designing REST API endpoints.
4. Working with SQL and SQLite databases.
5. Integrating an external AI API.
6. Processing and analyzing unstructured text.
7. Detecting patterns using Python and regular expressions.
8. Performing basic URL analysis.
9. Implementing risk-scoring logic.
10. Managing source code using Git and GitHub.

---

# 🚀 Future Enhancements

Planned improvements include:

* Real-time company verification
* Domain age and WHOIS analysis
* Phishing URL detection
* Google Safe Browsing integration
* Email header analysis
* Recruiter profile verification
* Machine-learning based scam classification
* Explainable AI risk scoring
* Multi-language support
* Browser extension
* Job portal integration
* PDF analysis reports
* Improved company reputation checking

---

# 📌 Important Disclaimer

ScamLens provides **automated risk indicators and safety recommendations**.

A HIGH, MEDIUM, or LOW result does not guarantee that a job opportunity is fraudulent or legitimate.

Users should independently verify employers through official sources before:

* Making payments
* Sharing personal information
* Sharing banking information
* Clicking suspicious links
* Accepting employment offers

---

# 👩‍💻 Author

## Riya Agarkar

**B.Tech Information Technology**
Walchand Institute of Technology, Solapur

### Skills Used

`Python` · `Flask` · `HTML` · `CSS` · `JavaScript` · `SQL` · `SQLite` · `OpenAI API` · `Git` · `GitHub`

---

# ⭐ Project Repository

GitHub:

https://github.com/riyaagarkar/ScamLens

---

### 🛡️ ScamLens

**Smarter Job Safety. Safer Job Searching.**

Built to help job seekers identify suspicious recruitment signals before taking action.
