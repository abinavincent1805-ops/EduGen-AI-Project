
def create_curriculum(subject, topic, level, duration):

    curriculum = {
        "subject": subject,
        "topic": topic,
        "level": level,
        "duration": duration,

        "learning_objectives": [
            f"Understand the fundamental concepts of {topic}",
            f"Explain the important principles of {topic}",
            f"Identify the key features and applications of {topic}",
            f"Apply the concepts of {topic} through practical examples",
            f"Evaluate understanding of {topic} through assessment questions"
        ],

        "lesson_structure": [
            {
                "section": "Introduction",
                "duration": round(duration * 0.10),
                "purpose": "Introduce the topic and its importance"
            },
            {
                "section": "Concept Explanation",
                "duration": round(duration * 0.40),
                "purpose": "Explain the fundamental concepts in detail"
            },
            {
                "section": "Practical Examples",
                "duration": round(duration * 0.30),
                "purpose": "Demonstrate concepts through examples"
            },
            {
                "section": "Assessment",
                "duration": round(duration * 0.15),
                "purpose": "Evaluate student understanding"
            },
            {
                "section": "Summary",
                "duration": duration - (
                    round(duration * 0.10)
                    + round(duration * 0.40)
                    + round(duration * 0.30)
                    + round(duration * 0.15)
                ),
                "purpose": "Review the important learning points"
            }
        ]
    }

    return curriculum
