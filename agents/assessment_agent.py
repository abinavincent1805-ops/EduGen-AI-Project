
import json
from tools.gemini_client import generate_ai_content


def create_assessment(curriculum, content):

    subject = curriculum["subject"]
    topic = curriculum["topic"]
    level = curriculum["level"]

    lesson_content = json.dumps(content, indent=2)

    prompt = f"""
You are an expert educational assessment designer.

Create a high-quality assessment based ONLY on the lesson content.

SUBJECT: {subject}
TOPIC: {topic}
STUDENT LEVEL: {level}

LESSON CONTENT:
{lesson_content}

ASSESSMENT REQUIREMENTS:

1. Generate exactly 5 multiple-choice questions.
2. Each question must have exactly 4 options.
3. Only ONE option must be correct.
4. Questions must test concepts actually explained in the lesson.
5. Cover different parts of the lesson.
6. Use clear and simple language suitable for {level} students.
7. Include a meaningful explanation for every correct answer.
8. Avoid repeated or confusing questions.
9. Include a mixture of basic understanding and application questions.
10. Do not introduce concepts that are absent from the lesson.

ANSWER REQUIREMENTS:
- The answer must exactly match one of the four options.
- Ensure the selected answer is factually correct.
- Explanations must clearly explain why the answer is correct.

Return ONLY a valid JSON object in this exact format:

{{
    "questions": [
        {{
            "question": "Question text",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Correct option",
            "explanation": "Detailed explanation"
        }}
    ]
}}

Generate exactly 5 questions.
Do not add Markdown code fences around the JSON.
"""

    response = generate_ai_content(prompt)

    assessment = json.loads(response)

    questions = assessment.get("questions", [])

    if len(questions) != 5:
        raise ValueError("Assessment must contain exactly 5 questions.")

    for index, question in enumerate(questions, start=1):

        if len(question.get("options", [])) != 4:
            raise ValueError(
                f"Question {index} must contain exactly 4 options."
            )

        if question.get("answer") not in question["options"]:
            raise ValueError(
                f"Question {index} has an invalid correct answer."
            )

        if not question.get("explanation"):
            raise ValueError(
                f"Question {index} is missing its explanation."
            )

    return assessment
