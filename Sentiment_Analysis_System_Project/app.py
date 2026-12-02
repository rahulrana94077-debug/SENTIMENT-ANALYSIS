import streamlit as st
import pandas as pd
from textblob import TextBlob
from datetime import datetime

st.set_page_config(
    page_title="Sentiment Analysis System",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------
# Sentiment analysis functions
# ---------------------------
def analyze_sentiment(text: str) -> dict:
    """Analyze English text using TextBlob's built-in sentiment analyzer."""
    analysis = TextBlob(text)
    polarity = float(analysis.sentiment.polarity)
    subjectivity = float(analysis.sentiment.subjectivity)

    if polarity > 0:
        label = "Positive"
        emoji = "😊"
    elif polarity < 0:
        label = "Negative"
        emoji = "😞"
    else:
        label = "Neutral"
        emoji = "😐"

    return {
        "Sentiment": label,
        "Polarity": round(polarity, 3),
        "Subjectivity": round(subjectivity, 3),
        "Emoji": emoji,
    }


def add_to_history(text: str, result: dict) -> None:
    st.session_state.history.append(
        {
            "Text": text,
            "Sentiment": result["Sentiment"],
            "Polarity": result["Polarity"],
            "Subjectivity": result["Subjectivity"],
            "Analyzed At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )


if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------
# Sidebar navigation
# ---------------------------
st.sidebar.title("💬 Sentiment Analyzer")
st.sidebar.caption("Understand opinions in written text")
page = st.sidebar.radio(
    "NAVIGATION",
    ["Overview", "Single Text Analysis", "Bulk CSV Analysis", "Analysis History", "About Project"],
)
st.sidebar.divider()
st.sidebar.markdown("**Technology**")
st.sidebar.write("Python · TextBlob · Streamlit · Pandas")
st.sidebar.caption("Rule/lexicon-based sentiment analysis. No model training is required.")

# ---------------------------
# Shared visual helpers
# ---------------------------
def show_result(text: str, result: dict) -> None:
    color = {
        "Positive": "#16834A",
        "Negative": "#C0392B",
        "Neutral": "#9A6700",
    }[result["Sentiment"]]
    st.markdown(
        f"""
        <div style="background:{color}14; border:1px solid {color}55; border-radius:14px;
                    padding:18px 20px; margin:8px 0 16px 0;">
          <div style="font-size:14px; color:#475569;">Predicted sentiment</div>
          <div style="font-size:28px; font-weight:750; color:{color};">
            {result['Emoji']} {result['Sentiment']}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    c1.metric("Polarity", result["Polarity"], help="Ranges from -1 (negative) to +1 (positive).")
    c2.metric("Subjectivity", result["Subjectivity"], help="Ranges from 0 (more factual) to 1 (more opinion-based).")
    st.caption("Polarity scale: -1 = very negative · 0 = neutral · +1 = very positive")
    st.progress(max(0.0, min(1.0, (result["Polarity"] + 1) / 2)))


# ---------------------------
# Overview page
# ---------------------------
if page == "Overview":
    st.title("💬 Sentiment Analysis System")
    st.subheader("Analyze opinions in text using Natural Language Processing")
    st.write(
        "Enter a sentence or upload a CSV file to identify whether the language is "
        "positive, negative, or neutral. The system uses TextBlob to calculate sentiment polarity."
    )

    st.divider()
    total = len(st.session_state.history)
    positive = sum(row["Sentiment"] == "Positive" for row in st.session_state.history)
    negative = sum(row["Sentiment"] == "Negative" for row in st.session_state.history)
    neutral = sum(row["Sentiment"] == "Neutral" for row in st.session_state.history)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Analyses this session", total)
    m2.metric("Positive", positive)
    m3.metric("Negative", negative)
    m4.metric("Neutral", neutral)

    st.subheader("How it works")
    steps = [
        ("1. Enter text", "The user types a sentence or uploads customer reviews."),
        ("2. Analyze text", "TextBlob examines the words and their sentiment orientation."),
        ("3. Calculate scores", "The system gets polarity and subjectivity scores."),
        ("4. Show result", "The app labels the text Positive, Negative, or Neutral."),
    ]
    for title, description in steps:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.write(description)

    st.subheader("Try these sample sentences")
    samples = pd.DataFrame(
        {
            "Example text": [
                "I absolutely love this product. It is wonderful!",
                "This is a terrible experience. I am disappointed.",
                "The package arrived yesterday.",
            ],
            "Expected category": ["Positive", "Negative", "Neutral"],
        }
    )
    st.dataframe(samples, use_container_width=True, hide_index=True)

# ---------------------------
# Single text analysis page
# ---------------------------
elif page == "Single Text Analysis":
    st.title("📝 Single Text Analysis")
    st.write("Enter one sentence, product review, or comment below.")

    user_text = st.text_area(
        "Your text",
        placeholder="Example: I really love this product. The quality is excellent!",
        height=150,
    )

    if st.button("Analyze Sentiment", type="primary", use_container_width=True):
        if not user_text.strip():
            st.warning("Please enter some text before analyzing.")
        else:
            result = analyze_sentiment(user_text.strip())
            show_result(user_text, result)
            add_to_history(user_text.strip(), result)
            st.success("Analysis completed and added to this session's history.")

# ---------------------------
# Bulk CSV analysis page
# ---------------------------
elif page == "Bulk CSV Analysis":
    st.title("📁 Bulk CSV Analysis")
    st.write("Upload a CSV file containing a column of English text or customer reviews.")
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            if data.empty:
                st.warning("The uploaded CSV file is empty.")
            else:
                st.write("Preview of uploaded data")
                st.dataframe(data.head(10), use_container_width=True)
                text_columns = [c for c in data.columns if str(c).strip().lower() in {"review", "text", "comment", "sentence"}]
                default_column = text_columns[0] if text_columns else data.columns[0]
                selected_column = st.selectbox(
                    "Select the column containing the reviews/text:",
                    options=list(data.columns),
                    index=list(data.columns).index(default_column),
                )

                if st.button("Analyze All Reviews", type="primary", use_container_width=True):
                    work = data.copy()
                    work[selected_column] = work[selected_column].fillna("").astype(str)
                    valid_texts = work[selected_column].str.strip().ne("")
                    results = work.loc[valid_texts, selected_column].apply(analyze_sentiment)
                    result_frame = pd.DataFrame(results.tolist(), index=results.index)
                    output = work.loc[valid_texts].copy()
                    output["Sentiment"] = result_frame["Sentiment"]
                    output["Polarity"] = result_frame["Polarity"]
                    output["Subjectivity"] = result_frame["Subjectivity"]

                    for idx, row in output.iterrows():
                        add_to_history(str(row[selected_column]), {
                            "Sentiment": row["Sentiment"],
                            "Polarity": row["Polarity"],
                            "Subjectivity": row["Subjectivity"],
                            "Emoji": "",
                        })

                    st.session_state.bulk_result = output
                    st.success(f"Analyzed {len(output)} reviews successfully.")

                if "bulk_result" in st.session_state:
                    output = st.session_state.bulk_result
                    st.subheader("Analysis results")
                    counts = output["Sentiment"].value_counts().reindex(["Positive", "Negative", "Neutral"], fill_value=0)
                    a, b, c = st.columns(3)
                    a.metric("Positive", int(counts["Positive"]))
                    b.metric("Negative", int(counts["Negative"]))
                    c.metric("Neutral", int(counts["Neutral"]))
                    st.bar_chart(counts)
                    st.dataframe(output, use_container_width=True, hide_index=True)
                    csv_data = output.to_csv(index=False).encode("utf-8")
                    st.download_button(
                        "Download analyzed CSV",
                        data=csv_data,
                        file_name="sentiment_analysis_results.csv",
                        mime="text/csv",
                        use_container_width=True,
                    )
        except Exception as exc:
            st.error(f"Could not read this CSV file: {exc}")

# ---------------------------
# History page
# ---------------------------
elif page == "Analysis History":
    st.title("📊 Analysis History")
    if st.session_state.history:
        history = pd.DataFrame(st.session_state.history)
        st.dataframe(history, use_container_width=True, hide_index=True)
        st.download_button(
            "Download history as CSV",
            data=history.to_csv(index=False).encode("utf-8"),
            file_name="sentiment_analysis_history.csv",
            mime="text/csv",
        )
        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()
    else:
        st.info("No analyses yet. Go to Single Text Analysis or Bulk CSV Analysis to begin.")

# ---------------------------
# About page
# ---------------------------
else:
    st.title("ℹ️ About the Project")
    st.markdown("### Sentiment Analysis System using Python and NLP")
    st.write(
        "This beginner-friendly project uses TextBlob, a Python library for text processing and "
        "sentiment analysis. It calculates polarity and subjectivity for English text."
    )
    st.subheader("Technologies used")
    st.markdown(
        "- **Python:** Main programming language.\n"
        "- **TextBlob:** Calculates sentiment polarity and subjectivity.\n"
        "- **Streamlit:** Builds the interactive web interface.\n"
        "- **Pandas:** Reads CSV files and displays tabular results."
    )
    st.subheader("Understanding the scores")
    st.markdown(
        "- **Polarity:** Ranges from -1 (negative) to +1 (positive). A score of 0 is neutral.\n"
        "- **Subjectivity:** Ranges from 0 (more objective) to 1 (more subjective)."
    )
    st.subheader("Limitations")
    st.write(
        "TextBlob is a simple lexicon-based method. It may not understand sarcasm, context, "
        "slang, mixed opinions, or every language correctly. This project is intended for "
        "educational demonstration rather than high-stakes decisions."
    )

st.sidebar.divider()
st.sidebar.caption("Sentiment Analysis System · Python + NLP")
