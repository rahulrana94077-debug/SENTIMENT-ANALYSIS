# Sentiment Analysis System using Python and NLP

A beginner-friendly Streamlit application that analyzes English text and classifies it as **Positive**, **Negative**, or **Neutral** using TextBlob.

## Features

- Analyze a single sentence or customer review.
- Analyze many reviews from a CSV file.
- Display polarity and subjectivity scores.
- View analysis history during the current session.
- Download bulk analysis results and history as CSV files.
- View a simple dashboard and project explanation.

## Technologies

- Python
- TextBlob
- Streamlit
- Pandas

## Requirements

- Python 3.10 or newer recommended
- Internet connection for installing Python packages
- Visual Studio Code or another Python editor

## Run on Windows using VS Code

1. Extract this project ZIP file.
2. Open the extracted `Sentiment_Analysis_System_Project` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

5. Activate it in PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks script activation, run this for the current terminal session and activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

6. Install the libraries:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Start the application:

   ```powershell
   python -m streamlit run app.py
   ```

8. Open the local address shown in the terminal, usually `http://localhost:8501`.

## Test examples

Positive:

> I absolutely love this product. It is wonderful!

Negative:

> This is a terrible experience. I am disappointed.

Neutral:

> The package arrived yesterday.

For bulk testing, upload `data/sample_reviews.csv` from the **Bulk CSV Analysis** page.

## How it works

1. The user enters text or uploads a CSV file.
2. TextBlob analyzes the English text.
3. TextBlob returns a polarity score and a subjectivity score.
4. The app labels the text Positive when polarity is above zero, Negative when below zero, and Neutral when exactly zero.
5. The result is shown in the Streamlit interface.

## Understanding the scores

- **Polarity:** ranges from -1 to +1. Negative values indicate negative sentiment, positive values indicate positive sentiment, and zero is neutral.
- **Subjectivity:** ranges from 0 to 1. Lower values are more objective; higher values are more subjective.

## Important limitation

This first, simple version uses TextBlob's built-in lexicon/rule-based sentiment analyzer. It does **not** train a machine-learning model. It may misinterpret sarcasm, context, slang, mixed opinions, and some negations. It is designed for learning and demonstration, not high-stakes decisions.
