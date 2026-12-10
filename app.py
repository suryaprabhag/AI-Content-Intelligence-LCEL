import streamlit as st
from groq import APIError, RateLimitError

from chains import build_content_workflow


st.set_page_config(
    page_title="AI-Powered Content Intelligence",
    page_icon="📝",
)

st.markdown(
    """
    <style>
    .content-header {
        background: linear-gradient(115deg, #4c1d95, #4338ca 55%, #0369a1);
        color: white;
        padding: 1.8rem 2rem;
        margin-bottom: 1.5rem;
        border-radius: 1.25rem;
    }

    .content-header h1 {
        color: white;
        font-size: clamp(1.65rem, 4vw, 2.4rem);
        line-height: 1.15;
        padding: 0;
        margin: 0 0 0.6rem;
    }

    .content-header p {
        color: #e0e7ff;
        margin: 0;
    }

    div[data-testid="stForm"] {
        border: 1px solid #8b5cf6;
        border-radius: 1rem;
        padding: 1.25rem;
    }

    div[data-testid="stFormSubmitButton"] button[kind="primary"] {
        background: linear-gradient(100deg, #6d28d9, #1d4ed8);
        color: white;
        border: 0;
        border-radius: 0.75rem;
        font-weight: 700;
    }

    div[data-testid="stFormSubmitButton"] button[kind="primary"]:hover {
        background: linear-gradient(100deg, #5b21b6, #1e40af);
        color: white;
    }

    [data-baseweb="tab-list"] {
        gap: 0.4rem;
    }

    [data-baseweb="tab-list"] [role="tab"] {
        border-radius: 0.65rem 0.65rem 0 0;
        padding-inline: 0.75rem;
    }

    [data-baseweb="tab-list"] [role="tab"]:nth-child(1) { background: #ede9fe; }
    [data-baseweb="tab-list"] [role="tab"]:nth-child(2) { background: #dbeafe; }
    [data-baseweb="tab-list"] [role="tab"]:nth-child(3) { background: #dcfce7; }
    [data-baseweb="tab-list"] [role="tab"]:nth-child(4) { background: #fef3c7; }
    [data-baseweb="tab-list"] [role="tab"]:nth-child(5) { background: #fce7f3; }
    [data-baseweb="tab-list"] [role="tab"]:nth-child(6) { background: #cffafe; }

    [data-baseweb="tab-list"] [role="tab"] p {
        color: #1e293b;
    }

    [data-baseweb="tab-list"] [role="tab"][aria-selected="true"] {
        box-shadow: inset 0 -3px #6d28d9;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("AI-Powered Content Intelligence")

with st.form("content_form"):
    content_type = st.radio("Input type", ["Topic", "Text"], horizontal=True)
    content = st.text_area(
        "Enter a topic or paste your text",
        height=160,
    )
    submitted = st.form_submit_button("Generate report", type="primary")

if submitted:
    st.session_state.pop("report", None)

    if not content.strip():
        st.error("Enter a topic or paste some text.")
    else:
        try:
            with st.spinner("Generating your report…"):
                workflow = build_content_workflow()
                st.session_state["report"] = workflow.invoke(
                    {"content_type": content_type, "content": content},
                    config={"max_concurrency": 2},
                )
        except RateLimitError:
            st.error("Groq's rate limit was reached. Wait a moment and try again.")
        except APIError:
            st.error("Groq could not complete the request. Check your API key and model settings, then retry.")
        except ValueError as error:
            st.error(str(error))

report = st.session_state.get("report")

if report:
    metadata = report["metadata"]
    st.caption(
        f"Input type · {metadata['content_type'].title()}  |  "
        f"Input words · {metadata['word_count']}"
    )

    sections = {
        "summary": "📝 Summary",
        "keywords": "🏷️ Keywords",
        "questions": "❓ Q&A",
        "beginner_explanation": "💡 Beginner Guide",
        "social_post": "📣 Social Post",
        "follow_up_topics": "🧭 Follow-up Topics",
    }

    tabs = st.tabs(list(sections.values()))
    for tab, output_key in zip(tabs, sections):
        with tab:
            st.markdown(report["outputs"][output_key])