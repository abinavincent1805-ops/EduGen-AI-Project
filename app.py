
from workflow import run_edugen

# Run the complete EduGen workflow
result = run_edugen(
    subject="Computer Science",
    topic="Introduction to Python Programming",
    level="Beginner",
    duration=45
)

print("\n===== EDUGEN LANGGRAPH WORKFLOW =====")

print("\n--- CURRICULUM ---")
print(result["curriculum"])

print("\n--- EDUCATIONAL CONTENT ---")
for section, details in result["content"].items():
    print(f"\n{section}:")
    print(details)

print("\n--- ASSESSMENT ---")
for i, question in enumerate(result["assessment"]["questions"], start=1):
    print(f"\nQ{i}. {question['question']}")
    for option in question["options"]:
        print("-", option)
    print("Answer:", question["answer"])
    print("Explanation:", question["explanation"])

print("\n--- REVIEW REPORT ---")

review = result["review"]

print("Status:", review["status"])
print("Quality Score:", review["score"], "/ 100")

print("\nStrengths:")
for strength in review["strengths"]:
    print("-", strength)

print("\nIssues:")
for issue in review["issues"]:
    print("-", issue)

print("\nSuggestions:")
for suggestion in review["suggestions"]:
    print("-", suggestion)

print("\nOverall Message:")
print(review["message"])
