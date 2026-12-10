# AI-Powered Multi-Task Content Intelligence System

A Streamlit app that turns a topic or a passage of text into six content outputs in one request. It uses **LangChain Expression Language (LCEL)** to validate input, select the appropriate prompt, and run independent generation tasks in parallel with **Groq**.

## Live Demo

[Open the app on Streamlit](https://ai-content-intelligence-lcel.streamlit.app/)

Try a topic like `Retrieval augmented generation` or paste a passage to generate a six-part content report.

## Features

- **Topic mode** generates an overview of a subject you want to explore.
- **Text mode** summarizes a pasted passage and instructs the model to ground factual claims in the supplied text.
- **Six output tabs** display a summary, keywords, five questions with answers, a beginner-friendly explanation, a LinkedIn-style post, and suggested follow-up topics.
- **Input metadata** shows the selected mode and word count.
- **Error handling** provides feedback for blank input, configuration issues, and Groq API errors.

## How the LCEL Workflow Works

| LCEL component | Role in the application |
| --- | --- |
| `RunnableLambda` | Cleans and validates the topic or passage |
| `RunnableBranch` | Selects the topic or text prompt for the summary |
| `RunnableParallel` | Runs the six content generation tasks independently with bounded concurrency |
| `RunnablePassthrough` | Carries the validated input, including the original text, into the report |
| `RunnableAssign` | Adds the input mode and word count |
| `RunnableSequence` | Connects validation, report generation, and metadata enrichment |

## Tech Stack

Python · Streamlit · LangChain LCEL · Groq · `python-dotenv`

## Project Files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface, report tabs, and error messages |
| `chains.py` | Input validation and LCEL workflow |
| `prompts.py` | Summary prompts and instructions for the other five outputs |
| `config.py` | Environment configuration and Groq chat model setup |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local files such as `.env` and `.venv/` |

## Run Locally

### 1. Set up the Python environment

Open PowerShell in the project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 2. Configure Groq

Create a `.env` file next to `app.py`:

```env
GROQ_API_KEY=your_actual_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder with your Groq API key. Keep `.env` local and out of version control.

### 3. Start the app

```powershell
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501), select **Topic** or **Text**, enter your input, and click **Generate report**.

## Try It

| Mode | Example input |
| --- | --- |
| Topic | `Retrieval augmented generation` |
| Text | `The library extended its weekend hours. It now closes at 8 p.m. on Saturdays and Sundays.` |

In the text example, check that the summary preserves the closing time and days. Generated wording can vary between runs.
