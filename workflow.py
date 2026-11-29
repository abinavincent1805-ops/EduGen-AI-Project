

from typing import TypedDict
from datetime import datetime
from langgraph.graph import StateGraph, START, END

from agents.curriculum_agent import create_curriculum
from agents.content_agent import create_content
from agents.assessment_agent import create_assessment
from agents.review_agent import review_content


class EduGenState(TypedDict, total=False):
    subject: str
    topic: str
    level: str
    duration: int
    curriculum: dict
    content: dict
    assessment: dict
    review: dict
    logs: list
    current_agent: str
    status: str
    error: str


def add_log(state, agent, message):
    logs = list(state.get("logs", []))

    logs.append({
        "agent": agent,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return logs


def curriculum_node(state):
    logs = add_log(
        state,
        "Curriculum Agent",
        "Started curriculum planning."
    )

    curriculum = create_curriculum(
        state["subject"],
        state["topic"],
        state["level"],
        state["duration"]
    )

    logs.append({
        "agent": "Curriculum Agent",
        "message": "Curriculum successfully created.",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return {
        "curriculum": curriculum,
        "logs": logs,
        "current_agent": "Curriculum Agent",
        "status": "Running"
    }


def content_node(state):
    logs = add_log(
        state,
        "Content Creation Agent",
        "Started educational content creation."
    )

    content = create_content(state["curriculum"])

    logs.append({
        "agent": "Content Creation Agent",
        "message": "Educational content successfully generated.",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return {
        "content": content,
        "logs": logs,
        "current_agent": "Content Creation Agent",
        "status": "Running"
    }


def assessment_node(state):
    logs = add_log(
        state,
        "Assessment Agent",
        "Started assessment generation."
    )

    assessment = create_assessment(
        state["curriculum"],
        state["content"]
    )

    logs.append({
        "agent": "Assessment Agent",
        "message": "Assessment successfully generated.",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return {
        "assessment": assessment,
        "logs": logs,
        "current_agent": "Assessment Agent",
        "status": "Running"
    }


def review_node(state):
    logs = add_log(
        state,
        "Review Agent",
        "Started educational quality review."
    )

    review = review_content(
        state["content"],
        state["assessment"]
    )

    logs.append({
        "agent": "Review Agent",
        "message": "Educational quality review completed.",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return {
        "review": review,
        "logs": logs,
        "current_agent": "Review Agent",
        "status": "Completed"
    }


builder = StateGraph(EduGenState)

builder.add_node("curriculum", curriculum_node)
builder.add_node("content", content_node)
builder.add_node("assessment", assessment_node)
builder.add_node("review", review_node)

builder.add_edge(START, "curriculum")
builder.add_edge("curriculum", "content")
builder.add_edge("content", "assessment")
builder.add_edge("assessment", "review")
builder.add_edge("review", END)

edugen_workflow = builder.compile()


def run_edugen(subject, topic, level, duration):

    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Please enter a valid subject.")

    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Please enter a valid topic.")

    if level not in ["Beginner", "Intermediate", "Advanced"]:
        raise ValueError(
            "Student level must be Beginner, Intermediate, or Advanced."
        )

    if isinstance(duration, bool) or not isinstance(duration, int):
        raise ValueError("Lesson duration must be a whole number.")

    if duration < 10 or duration > 180:
        raise ValueError(
            "Lesson duration must be between 10 and 180 minutes."
        )

    initial_state = {
        "subject": subject.strip(),
        "topic": topic.strip(),
        "level": level,
        "duration": duration,
        "logs": [],
        "status": "Started"
    }

    try:
        result = edugen_workflow.invoke(initial_state)
        return result

    except Exception as error:
        raise RuntimeError(
            f"EduGen workflow failed: {error}"
        ) from error
