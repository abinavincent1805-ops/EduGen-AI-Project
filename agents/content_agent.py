
import json
from tools.gemini_client import generate_ai_content


def create_content(curriculum):

    subject = curriculum["subject"]
    topic = curriculum["topic"]
    level = curriculum["level"]
    duration = curriculum["duration"]

    learning_objectives = json.dumps(
        curriculum["learning_objectives"],
        indent=2
    )

    lesson_structure = json.dumps(
        curriculum["lesson_structure"],
        indent=2
    )

    prompt = f"""
You are an expert educational content developer and Python teacher.

Create a complete educational lesson using the curriculum plan below.

LESSON DETAILS:
Subject: {subject}
Topic: {topic}
Student Level: {level}
Duration: {duration} minutes

CURRICULUM LEARNING OBJECTIVES:
{learning_objectives}

CURRICULUM LESSON STRUCTURE:
{lesson_structure}

IMPORTANT COORDINATION RULES:

1. Follow all learning objectives provided by the Curriculum Agent.
2. Do not replace or ignore the curriculum objectives.
3. Organize the lesson according to the provided lesson structure.
4. Respect the time allocated to each lesson section.
5. Ensure the educational content supports every learning objective.
6. Do not introduce unrelated topics.
7. Keep the explanations appropriate for the student level.

CONTENT REQUIREMENTS:

1. Learning Objectives:
Include all the learning objectives supplied by the Curriculum Agent.

2. Introduction:
Introduce the topic in simple and engaging language.
Explain its importance and real-world applications.

3. Main Content:
Explain the important concepts in detail.
Use clear headings and subheadings.
Explain technical terms.
Include relevant examples.
Follow the curriculum lesson structure.

4. Examples:
Include multiple practical examples.
For programming topics, provide correct and executable code.
Use proper Markdown code blocks with the correct language identifier.
Explain the code and its output clearly.
Keep statements on separate lines.

5. Summary:
Summarize the important concepts.
Connect the summary to the curriculum learning objectives.

FORMATTING REQUIREMENTS:
Use Markdown headings and subheadings.
Use bullet points and numbered lists where appropriate.
Highlight important terms using bold text.
Format code clearly.
Avoid unnecessary repetition.

DEPTH REQUIREMENTS:
Provide detailed explanations suitable for independent study.
Do not give overly short notes.
Maintain accuracy and logical organization.

Return ONLY a valid JSON object with these exact keys:

{{
    "Learning Objectives": "Learning objectives from the curriculum",
    "Introduction": "Detailed lesson introduction",
    "Main Content": "Complete explanation of the topic",
    "Examples": "Practical examples with explanations",
    "Summary": "Complete lesson summary"
}}

Do not add Markdown code fences around the JSON.
Ensure all five keys are present and contain meaningful content.
"""

    response = generate_ai_content(prompt)

    content = json.loads(response)

    required_sections = [
        "Learning Objectives",
        "Introduction",
        "Main Content",
        "Examples",
        "Summary"
    ]

    for section in required_sections:
        if section not in content or not content[section]:
            raise ValueError(
                f"Generated lesson is missing: {section}"
            )

    return content
