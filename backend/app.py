import os
import json
import PyPDF2
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("Missing OPENAI_API_KEY in .env")

client = OpenAI(api_key=OPENAI_API_KEY)

app = Flask(__name__)
CORS(app)

def extract_text_from_pdf(file_obj):
    reader = PyPDF2.PdfReader(file_obj)
    text = ""
    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t + "\n"
    return text.lower().strip()

def call_openai_for_skills(resume_text, company_name, job_role):
    system_msg = (
        "You are an AI that analyzes resumes. "
        "Return ONLY valid JSON with these fields: "
        "company, job_role, company_required_skills, matched_skills, missing_skills, match_score."
    )

    user_msg = f"""
    Company: {company_name}
    Job Role: {job_role}

    Resume Text:
    {resume_text[:15000]}

    TASK:
    - Generate required skills for this company & role.
    - Identify which skills appear in resume.
    - List missing skills.
    - Calculate match_score (integer 0–100).
    - Return STRICT JSON only.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg}
        ],
        temperature=0
    )

    raw = response.choices[0].message.content.strip()

    # Try direct JSON parse
    try:
        return json.loads(raw)
    except:
        # Trim extra text and extract JSON
        start, end = raw.find("{"), raw.rfind("}")
        if start != -1 and end != -1:
            return json.loads(raw[start:end+1])
        raise ValueError("Invalid JSON returned", raw)

@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return jsonify({"error": "No resume uploaded"}), 400

    file = request.files["resume"]
    company = request.form.get("company_name", "")
    job_role = request.form.get("job_role", "")

    if not job_role:
        return jsonify({"error": "Enter job role"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Upload PDF only"}), 400

    try:
        text = extract_text_from_pdf(file)
        if not text:
            return jsonify({"error": "Could not extract text"}), 422
    except Exception as e:
        return jsonify({"error": f"PDF read error: {str(e)}"}), 500

    try:
        result = call_openai_for_skills(text, company, job_role)
    except Exception as e:
        return jsonify({"error": f"AI error: {str(e)}"}), 500

    return jsonify(result)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"ok": True, "message": "AI Resume Analyzer backend running 🚀"})

if __name__ == "__main__":
    app.run(debug=True)
