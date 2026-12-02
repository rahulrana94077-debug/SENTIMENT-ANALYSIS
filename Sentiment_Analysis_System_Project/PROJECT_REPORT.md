# Project Report: Sentiment Analysis System using Python and NLP

## 1. Abstract

The Sentiment Analysis System is a web application developed using Python, TextBlob, Streamlit, and Pandas. It analyzes English text and categorizes it as Positive, Negative, or Neutral. The application accepts an individual sentence or a CSV file containing multiple reviews. It displays sentiment polarity and subjectivity scores and allows users to download analysis results.

## 2. Problem Statement

Businesses and online platforms receive many written comments and customer reviews. Reading every review manually can take time. This project demonstrates a simple way to automatically identify the general sentiment expressed in English text.

## 3. Objectives

- Understand a practical application of Natural Language Processing.
- Analyze English sentences and customer reviews.
- Classify text into positive, negative, or neutral categories.
- Display polarity and subjectivity scores.
- Provide a simple interface for single-text and CSV analysis.

## 4. Technologies Used

- **Python:** Main programming language.
- **TextBlob:** Text processing and sentiment analysis library.
- **Streamlit:** Framework for the interactive web application.
- **Pandas:** CSV reading, data handling, and tabular display.

## 5. Methodology

1. The user enters a sentence or uploads a CSV file containing text.
2. TextBlob analyzes the text using its built-in sentiment analyzer.
3. The analyzer returns polarity and subjectivity values.
4. The application uses the polarity value to assign a label:
   - Polarity greater than 0: Positive
   - Polarity less than 0: Negative
   - Polarity equal to 0: Neutral
5. The application displays the result and can save it in the current session history.

## 6. Main Features

- Overview dashboard.
- Single text analysis.
- Bulk CSV analysis.
- Polarity and subjectivity display.
- Session analysis history.
- CSV download of results.
- About page explaining the system.

## 7. Applications

- Analyzing product reviews.
- Understanding customer feedback.
- Reviewing comments about services.
- Basic opinion analysis for educational demonstrations.

## 8. Advantages

- Simple and easy-to-use interface.
- Fast analysis of short English text.
- Supports multiple reviews through CSV upload.
- Demonstrates a practical use of NLP.

## 9. Limitations

- Designed primarily for English text.
- May misunderstand sarcasm, context, slang, and mixed opinions.
- TextBlob's polarity is a lexicon-based estimate, not a guarantee of the writer's actual emotion.
- This version does not train a machine-learning or deep-learning model.

## 10. Future Scope

- Add multilingual sentiment analysis.
- Improve handling of sarcasm and context.
- Add a labelled neutral category using a trained classifier.
- Compare TextBlob with machine-learning models such as Logistic Regression and advanced transformer models.

## 11. Conclusion

The project demonstrates how Natural Language Processing can be used to analyze written opinions. TextBlob provides sentiment scores, while Streamlit makes the system accessible through a simple web interface. The project provides practical experience with Python, NLP, CSV handling, and web application development.

## 12. Sample Viva Questions

**Q1. What is sentiment analysis?**  
Sentiment analysis is an NLP task that identifies the opinion or sentiment expressed in text.

**Q2. What is NLP?**  
Natural Language Processing is a field of AI that helps computers process and analyze human language.

**Q3. What is TextBlob?**  
TextBlob is a Python library that provides simple text-processing tools, including sentiment analysis.

**Q4. What is polarity?**  
Polarity is a score from -1 to +1 that indicates negative or positive sentiment.

**Q5. What is subjectivity?**  
Subjectivity is a score from 0 to 1 indicating whether text is more objective or opinion-based.

**Q6. Why is Streamlit used?**  
Streamlit is used to build an interactive web application using Python.

**Q7. Does this project train a machine-learning model?**  
No. This original beginner version uses TextBlob's built-in sentiment analyzer. It does not train a separate model.
