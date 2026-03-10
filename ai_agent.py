import os
import json
import google.generativeai as genai
from dotenv import load_dotenv
from models import GuidelineRequest

load_dotenv()

# Configure the Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

genai.configure(api_key=GEMINI_API_KEY)

# Use the recommended general purpose model
MODEL_NAME = "gemini-1.5-pro-latest" # Or "gemini-1.5-flash" depending on needs. Pro handles complex reasoning better

def generate_guideline(request: GuidelineRequest) -> str:
    """
    Generate an SAT prep guideline using the Google Gemini model.
    """
    model = genai.GenerativeModel(MODEL_NAME)

    # Structure the input data for the prompt
    target_scores_str = f"Overall: {request.target_scores.overall if request.target_scores.overall else 'Not specified'}"
    target_scores_str += f", Math: {request.target_scores.math if request.target_scores.math else 'Not specified'}"
    target_scores_str += f", Reading/Writing: {request.target_scores.reading_writing if request.target_scores.reading_writing else 'Not specified'}"

    # Summarize performance data for the prompt to avoid overwhelming the context window,
    # but still provide all necessary details.
    performance_summary = json.dumps([day.model_dump() for day in request.performance_data], indent=2)

    prompt = f"""
You are an expert SAT tutor and test prep strategist.

Your task is to create a highly personalized, comprehensive SAT study guideline for a student based on their past 7 days of practice performance.

Here are the student's target scores:
{target_scores_str}

Here is the student's detailed performance data over the last 7 days (including time spent per question, skill, difficulty, domain, subject, and whether they got it correct):
```json
{performance_summary}
```

Based on this data, please generate a detailed guideline that includes:
1. **Performance Analysis:** A brief analysis of their strengths and weaknesses based on the provided data (e.g., accuracy by difficulty, time management issues, weak subjects/domains).
2. **High-Level Strategy:** Overall strategic advice on how they can bridge the gap between their current performance and their target score.
3. **Weekly Topic Focus:** Specific domains, subjects, and skills they need to focus on this week based on where they lost the most points or spent too much time.
4. **Day-by-Day Study Schedule:** A concrete, actionable 7-day study plan detailing what they should do each day (e.g., specific types of practice problems, review sessions, timed sections).

Provide the output in a clean, readable Markdown format.
"""

    try:
        response = model.generate_content(prompt)
        if response.text:
            return response.text
        else:
            return "Failed to generate a guideline: The model did not return text."
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        raise RuntimeError(f"Failed to generate guideline due to an API error: {e}")
