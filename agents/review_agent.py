

import json
from tools.gemini_client import generate_ai_content


def review_content(content, assessment=None):

    prompt = f"""
You are a professional educational quality reviewer.

Your responsibility is to evaluate the generated educational lesson
and its assessment carefully.

LESSON CONTENT:
{json.dumps(content, indent=2)}

ASSESSMENT:
{json.dumps(assessment or {}, indent=2)}

EVALUATION CRITERIA:

1. COMPLETENESS:
Check whether all five required lesson sections are present.

2. ACCURACY:
Check whether the explanations and examples appear factually correct.
Identify questionable or incorrect information.

3. CLARITY:
Check whether explanations are understandable and well organized.

4. STUDENT LEVEL:
Check whether the content is appropriate for the intended student level.

5. EXAMPLES:
Check whether examples are relevant, useful, and properly explained.

6. ASSESSMENT:
Check whether there are exactly five questions.
Check whether every question has four options.
Check whether each correct answer matches one of the options.
Check whether the questions are based on the lesson.

7. EDUCATIONAL VALUE:
Check whether the lesson supports the stated learning objectives.

SCORING:
- Give a score between 0 and 100.
- Be fair and critical.
- Do not automatically give 100.
- Deduct marks for missing sections, incorrect answers,
  confusing explanations, or major content problems.
- Approve only when the content is suitable for students
  and has no major issues.

Return ONLY a valid JSON object in this format:

{{
    "status": "Approved or Needs Improvement",
    "score": 85,
    "strengths": [
        "Strength 1",
        "Strength 2"
    ],
    "issues": [
        "Issue 1"
    ],
    "suggestions": [
        "Suggestion 1"
    ],
    "message": "Overall review message"
}}

Ensure the score is an integer between 0 and 100.
Do not add Markdown code fences.
"""

    response = generate_ai_content(prompt)

    review = json.loads(response)

    required_fields = [
        "status",
        "score",
        "strengths",
        "issues",
        "suggestions",
        "message"
    ]

    for field in required_fields:
        if field not in review:
            raise ValueError(f"Review report is missing: {field}")

    if not isinstance(review["score"], int) or not 0 <= review["score"] <= 100:
        raise ValueError("Review score must be an integer between 0 and 100.")

    return review
