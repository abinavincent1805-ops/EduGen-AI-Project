# EduGen – AI Educational Content Development System

## 1. Project Overview

EduGen is an AI-powered educational content development system designed to help teachers and students generate structured and comprehensive learning materials.

The system uses multiple specialized agents coordinated through LangGraph to automate curriculum planning, educational content generation, assessment creation, and quality review.

The application provides an interactive Streamlit interface through which users can enter lesson details and obtain organized educational materials.

**Domain:** Education / EdTech

## 2. Problem Statement

Preparing structured educational materials requires considerable time and effort from educators. Creating lesson plans, writing explanations, preparing assessments, and reviewing content are often performed separately.

EduGen addresses this problem by integrating these activities into a single multi-agent system. It automates different stages of educational content development and helps users generate organized learning resources efficiently.

## 3. Project Objectives

- Generate structured curriculum plans and learning objectives.
- Create detailed educational learning content.
- Generate multiple-choice assessment questions.
- Review generated content using an AI reviewer.
- Coordinate specialized agents through a LangGraph workflow.
- Validate generated content before further processing.
- Provide an interactive interface for generating and downloading learning materials.

## 4. Dataset and Knowledge-Base Description

EduGen does not use a separately prepared machine-learning training dataset or a custom external knowledge-base database.

Instead, the system uses the following information sources:

- **User-provided inputs:** Subject, topic, student level, and lesson duration supplied through the application.
- **Google Gemini API:** Provides AI-generated educational explanations, examples, assessment questions, and review feedback.
- **Curriculum planning rules:** The curriculum planning agent uses predefined logic to structure learning objectives and lesson time allocation.
- **Content validation:** A local validation utility checks generated content for required structural elements.

The generated material depends on the user's input and the responses received from the Gemini API.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Multi-agent workflow orchestration |
| Google Gemini API | AI-powered content generation and review |
| Streamlit | Interactive web application |
| JSON | Structured information exchange |
| Python Unittest | Automated testing |

## 6. Specialized Agents

### 6.1 Curriculum Planning Agent

Creates learning objectives and a structured lesson plan with time allocation based on the topic, student level, and duration.

This agent uses predefined planning logic.

### 6.2 Content Creation Agent

Uses the Gemini API to generate detailed educational content based on the prepared curriculum, including explanations and practical examples.

### 6.3 Assessment Agent

Generates five multiple-choice questions with four options, correct answers, and explanations to evaluate student understanding.

### 6.4 Review Agent

Uses the Gemini API to review the generated lesson and assessment based on completeness, accuracy, clarity, and educational value.

## 7. System Architecture

EduGen follows a sequential multi-agent architecture in which specialized agents perform different tasks and share information through LangGraph state management.

### 7.1 Architecture Workflow

The following diagram illustrates the complete workflow of the EduGen system.

```mermaid
flowchart TD
    A[Start] --> B[User Input]
    B --> C[Curriculum Planning Agent]
    C --> D[Content Creation Agent]
    D --> E[Content Validation Tool]
    E --> F[Assessment Agent]
    F --> G[Review Agent]
    G --> H[Display Results in Streamlit]
    H --> I[End]
```

### 7.2 Workflow Description

1. **User Input:** The user enters the subject, topic, student level, and lesson duration through the Streamlit interface.

2. **Curriculum Planning Agent:** Prepares learning objectives and a structured lesson plan with time allocation.

3. **Content Creation Agent:** Generates detailed educational learning material using the Google Gemini API.

4. **Content Validation Tool:** Checks the generated content for required structural elements before further processing.

5. **Assessment Agent:** Generates multiple-choice questions, options, correct answers, and explanations.

6. **Review Agent:** Evaluates the generated educational material based on completeness, accuracy, clarity, and educational value.

7. **Final Output:** The generated curriculum, learning content, assessment, and review results are displayed through the Streamlit interface.

### 7.3 Workflow Orchestration

LangGraph manages the workflow sequence and shared state between the specialized agents. The system maintains relevant information such as user inputs, generated content, validation results, assessment outputs, review results, and agent execution logs.

This architecture allows the different components to work together in an organized workflow for automated educational content development.
## 8. Main Features

- Automated curriculum planning.
- AI-generated educational lessons.
- Detailed explanations and practical examples.
- Automatic MCQ generation.
- AI-based quality review.
- Content validation.
- Workflow execution logs.
- Input validation and error handling.
- Downloadable study materials.
- Interactive Streamlit web interface.

## 9. Project Structure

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
├── .gitignore
├── app.py
├── workflow.py
├── streamlit_app.py
└── README.md
```

The `.env` file is created locally to store the API key and is excluded from GitHub using `.gitignore`.

## 10. Installation and Configuration

### Step 1: Clone the Repository

```bash
git clone https://github.com/abinavincent1805-ops/EduGen-AI-Project.git
cd EduGen-AI-Project
```

### Step 2: Create a Virtual Environment

```bash
py -3.14 -m venv .venv
```

### Step 3: Activate the Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install langgraph google-genai python-dotenv streamlit
```

### Step 5: Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add the following:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Security Note:** Never upload your actual API key or `.env` file to a public repository.

## 11. Running the Application

Execute the following command:

```bash
streamlit run streamlit_app.py
```

Open the local URL displayed in the terminal to access the application.

## 12. Evaluation Methodology and Testing

The project was evaluated through automated unit testing and manual application testing.

### Automated Testing

The following command executes the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover input validation, valid and invalid lesson durations, student levels, and workflow execution using mocked responses.

### Testing Results

- Total automated tests: 15
- Passed tests: 15
- Failed tests: 0

All 15 automated tests passed successfully during the latest recorded test execution.

### Manual Application Testing

The application was also tested through its main interface features:

- Curriculum generation.
- Learning content generation.
- MCQ assessment generation.
- AI review.
- Agent execution logs.
- Python and HTML example generation.

These tests demonstrate the main application workflow and its user-facing functionality.

## 13. Application Demonstration

The Streamlit application provides the following sections:

1. **Curriculum:** Displays learning objectives and lesson structure.
2. **Learning Content:** Displays AI-generated educational material.
3. **Assessment:** Displays MCQs, answers, and explanations.
4. **AI Review:** Displays the review of generated educational content.
5. **Agent Logs:** Displays agent execution information.

The application also supports downloading generated study materials as text files.

Screenshots of the application and its outputs can be included in the repository under a `screenshots/` folder.

## 14. Deployment

EduGen has been deployed using Streamlit Community Cloud.

The deployed application allows users to access the interface through a web browser without manually running the project locally.

The Gemini API key is configured through the deployment platform's secrets settings rather than being stored in the public repository.

Live Application: [EduGen Web App](https://edugen-ai-project.streamlit.app)

## 15. Limitations

- The curriculum planning agent currently uses predefined planning logic rather than an AI language model.
- Generated educational content depends on the responses received from the Gemini API.
- AI-generated information may require verification by educators.
- The content validator checks required structural elements but does not independently guarantee factual correctness.
- The current assessment system primarily generates multiple-choice questions.
- The application depends on API availability and an internet connection for Gemini-powered features.

## 16. Future Improvements

- Support additional educational subjects and learning levels.
- Introduce more assessment formats and difficulty levels.
- Improve curriculum and content consistency.
- Add human approval and editing before publishing educational materials.
- Provide additional downloadable document formats.
- Improve evaluation using a broader set of end-to-end test scenarios.

## 17. Conclusion

EduGen demonstrates how multiple specialized agents can collaborate through LangGraph to automate educational content development.

By combining curriculum planning, AI-generated learning materials, assessment generation, content validation, and quality review, the system provides an integrated platform for creating structured educational resources.

The project demonstrates the practical application of agent-based AI workflows in the education domain.

## 18. References

1. LangGraph Documentation – https://docs.langchain.com/oss/python/langgraph/overview
2. Google Gemini API Documentation – https://ai.google.dev/gemini-api/docs
3. Streamlit Documentation – https://docs.streamlit.io/
4. Python Documentation – https://docs.python.org/3/
5. Python Unittest Documentation – https://docs.python.org/3/library/unittest.html

## 19. Acknowledgements

This project was developed as part of the Bleep Education Internship Programme.

The project provided practical experience in Python programming, AI-powered content generation, multi-agent workflow orchestration, application development, and software testing.
