
from tools.gemini_client import generate_ai_content

prompt = """
Explain what Python programming is
in simple language for a beginner student.
Give three important points.
"""

print("\n===== TESTING GEMINI AI =====")

response = generate_ai_content(prompt)

print("\nGemini AI Response:")
print(response)
