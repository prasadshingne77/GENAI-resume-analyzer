import google.generativeai as genai
import json

genai.configure(api_key="your_API_key")

model = genai.GenerativeModel("models/gemini-2.5-flash")

def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume and return ONLY valid JSON.

    Format:

    {{
        "ats_score":
        "grammar_score": 
        "formatting_score": 
        "readability_score":

        "strengths": [
        ],

        "areas_to_improve": [
        ],

        "missing_skills": [
        ],

        "recommendations": [
        ],

        "summary_review": "Professional summary feedback here"
    }}

    Resume:
    {resume_text}
    """

    response = model.generate_content(prompt)

    cleaned_response = response.text.strip()

    cleaned_response = cleaned_response.replace("```json", "")
    cleaned_response = cleaned_response.replace("```", "")

    return json.loads(cleaned_response)