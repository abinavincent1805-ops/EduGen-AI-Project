
# EduGen – AI Educational Content Development System

## 1. Project Overview

EduGen is an AI-powered educational content development system designed to help teachers and students generate structured learning materials.

The system uses multiple specialized agents coordinated through LangGraph to create lesson plans, educational content, assessments, and quality review reports.

## 2. Project Objectives

- Generate structured curriculum plans.
- Create detailed educational learning content.
- Generate multiple-choice assessment questions.
- Review educational content using an AI reviewer.
- Coordinate multiple specialized agents through a workflow.
- Provide an interactive user interface for generating learning materials.

## 3. Technologies Used

- Python – Main programming language.
- LangGraph – Multi-agent workflow orchestration.
- Google Gemini API – AI content generation.
- Streamlit – Web application interface.
- JSON – Structured information exchange.
- Python Unittest – Automated testing.

## 4. Specialized Agents

### 1. Curriculum Planning Agent
Creates learning objectives and a structured lesson plan with time allocation.

### 2. Content Creation Agent
Generates detailed educational content based on the curriculum, including explanations and practical examples.

### 3. Assessment Agent
Creates five multiple-choice questions with four options, correct answers, and explanations.

### 4. Review Agent
Evaluates the generated lesson and assessment based on completeness, accuracy, clarity, and educational value.

## 5. System Architecture

The agents work together in the following sequence:

1. User enters lesson details.
2. Curriculum Agent prepares the curriculum.
3. Content Creation Agent generates the lesson.
4. Assessment Agent creates questions and answers.
5. Review Agent evaluates the generated material.
6. The final results are displayed through the Streamlit interface.

LangGraph manages the workflow and shared state between the agents.

## 6. Main Features

- Automated curriculum planning.
- AI-generated educational lessons.
- Practical examples and explanations.
- Automatic MCQ generation.
- AI-based quality review.
- Workflow execution logs.
- Input validation and error handling.
- Downloadable study materials.
- Interactive web interface.

## 7. Project Structure

```text
EduGen_AI_Project/
│
├── agents/
│   ├── curriculum_agent.py
│   ├── content_agent.py
│   ├── assessment_agent.py
│   └── review_agent.py
│
├── tools/
│   ├── gemini_client.py
│   └── content_validator.py
│
├── tests/
│   └── test_workflow.py
│
├── .env
├── .gitignore
├── app.py
├── workflow.py
├── streamlit_app.py
└── README.md
```

## 8. Installation and Setup

### Step 1: Clone the project

```bash
git clone <your-github-repository-url>
cd EduGen_AI_Project
```

### Step 2: Create a virtual environment

```bash
py -3.14 -m venv .venv
```

### Step 3: Activate the environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install langgraph google-genai python-dotenv streamlit
```

### Step 5: Configure the Gemini API key

Create a `.env` file in the project root directory.

Add:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key. Never upload this file publicly.

## 9. Running the Application

Run the Streamlit application using:

```bash
streamlit run streamlit_app.py
```

Open the local URL displayed in the terminal.

## 10. Running Automated Tests

Execute the following command:

```bash
python -m unittest discover -s tests -v
```

The test suite checks input validation, valid and invalid durations, student levels, and workflow execution using mocked responses.

## 11. Testing Results

The current automated test suite contains 13 test scenarios.

All 13 tests passed successfully during development.

## 12. Future Improvements

- Add support for multiple educational subjects.
- Generate downloadable PDF study materials.
- Improve curriculum and content consistency.
- Add human approval and editing before publishing content.
- Deploy the application online.
- Add more assessment formats and difficulty levels.

## 13. Conclusion

EduGen demonstrates how multiple specialized agents can collaborate through LangGraph to automate educational content development.

It combines curriculum planning, AI-generated learning materials, assessment generation, and quality review into one interactive application.
