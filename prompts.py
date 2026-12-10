from langchain_core.prompts import ChatPromptTemplate


TOPIC_SUMMARY_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Write a concise overview of the user's topic in 2–3 sentences."),
    ("human", "{content}"),
])

TEXT_SUMMARY_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "Summarize the supplied passage in 2–3 sentences. "
        "Use only facts from the passage.",
    ),
    ("human", "{content}"),
])

CONTENT_TASKS = {
    "keywords": (
        "Return only a Markdown bullet list of up to 8 keywords or phrases. "
        "Omit headings, explanations, and follow-up suggestions."
    ),
    "beginner_explanation": (
        "Explain the main idea in 3 to 5 short sentences for a beginner. "
        "Use plain language and at most one simple example."
    ),
    "questions": (
        "Generate exactly 5 distinct question-and-answer pairs. "
        "Number them and put each answer directly below its question."
    ),
    "social_post": "Write a short, ready-to-publish LinkedIn post under 100 words.",
    "follow_up_topics": (
        "Suggest 3 related topics to explore next. "
        "Add one sentence explaining each suggestion."
    ),
}


def build_task_prompt(task_instruction: str) -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        (
            "system",
            "{task_instruction}\n\n"
            "Input mode: {content_type}.\n"
            "For topic mode, use general knowledge. "
            "For text mode, ground factual claims in the supplied passage. "
            "Present follow-up topics as suggestions.",
        ),
        ("human", "{content}"),
    ]).partial(task_instruction=task_instruction)