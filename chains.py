from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableAssign,
    RunnableBranch,
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough,
    RunnableSequence,
)

from config import get_chat_model
from prompts import (
    CONTENT_TASKS,
    TEXT_SUMMARY_PROMPT,
    TOPIC_SUMMARY_PROMPT,
    build_task_prompt,
)

def clean_and_validate_input(data: dict[str, str]) -> dict[str, str]:
    content_type = data.get("content_type", "").strip().lower()
    original_input = data.get("content", "")

    if content_type not in {"topic", "text"}:
        raise ValueError("Choose Topic or Text.")

    cleaned_input = original_input.strip()

    if not cleaned_input:
        raise ValueError("Enter a topic or paste some text.")

    return {
        "content_type": content_type,
        "original_input": original_input,
        "content": cleaned_input,
    }


input_cleaner = RunnableLambda(clean_and_validate_input)

def build_summary_task(model):
    summary_prompt = RunnableBranch(
        (lambda data: data["content_type"] == "topic", TOPIC_SUMMARY_PROMPT),
        TEXT_SUMMARY_PROMPT,
    )
    return summary_prompt | model | StrOutputParser()


def build_summary_chain():
    return input_cleaner | build_summary_task(get_chat_model())


def build_content_workflow():
    model = get_chat_model()

    tasks = {"summary": build_summary_task(model)}
    for name, instruction in CONTENT_TASKS.items():
        tasks[name] = build_task_prompt(instruction) | model | StrOutputParser()

    generate_report = RunnableParallel(
        input=RunnablePassthrough(),
        outputs=RunnableParallel(**tasks),
    )

    add_metadata = RunnableAssign(
        RunnableParallel(
            metadata=RunnableLambda(
                lambda report: {
                    "content_type": report["input"]["content_type"],
                    "word_count": len(report["input"]["content"].split()),
                }
            ),
        )
    )

    return RunnableSequence(input_cleaner, generate_report, add_metadata)