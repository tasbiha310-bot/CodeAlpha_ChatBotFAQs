# CodeAlpha_ChatBotFAQs
My first chat bot FAQs related to computer and artificial intelligence 
Tech FAQ Chatbot 🤖

Project Overview

The Tech FAQ Chatbot is a Python-based application that answers frequently asked questions about Artificial Intelligence, Python, Machine Learning, Cybersecurity, and Computer Science.

It uses Natural Language Processing techniques to identify the most relevant answer from a predefined FAQ dataset.

Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- JSON

Features

- Interactive chatbot interface
- Predefined FAQ dataset
- Text preprocessing
- Similarity-based question matching
- Fallback response for unsupported questions
- Conversation history

Project Structure

CodeAlpha_FAQChatbot/
├── app.py
├── chatbot.py
├── faqs.json
├── requirements.txt
└── README.md

Installation

1. Clone or download this repository.
2. Install the required libraries:

pip install -r requirements.txt

3. Run the application:

streamlit run app.py

How It Works

The chatbot uses TF-IDF to convert questions into numerical vectors and cosine similarity to identify the closest matching FAQ question. It returns the corresponding answer when the match satisfies its conditions. Otherwise, it displays a fallback response.

Internship Project

Developed as part of the CodeAlpha Artificial Intelligence Internship.
