import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(Path(__file__).with_name(".env"))


def get_chat_model() -> ChatGroq:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL", "").strip()

    if not api_key or api_key == "your_actual_groq_api_key":
        raise ValueError("Set GROQ_API_KEY in your .env file.")

    if not model_name:
        raise ValueError("Set GROQ_MODEL in your .env file.")

    return ChatGroq(model=model_name, api_key=api_key)