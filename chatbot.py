import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data
with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]
answers = [faq["answer"] for faq in faqs]

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text

cleaned_questions = [clean_text(q) for q in questions]

# Convert questions into numerical vectors
vectorizer = TfidfVectorizer(ngram_range=(1, 2),stop_words="english")
faq_vectors = vectorizer.fit_transform(cleaned_questions)

# Find the most relevant answer
def get_answer(user_question):
    cleaned_input = clean_text(user_question)
    input_vector = vectorizer.transform([cleaned_input])

    similarities = cosine_similarity(
        input_vector, faq_vectors
    )[0]

    best_match = similarities.argmax()
    confidence = similarities[best_match]

    # Ignore common words
    common_words = {
        "what", "is", "the", "a", "an", "of",
        "define", "explain", "tell", "me", "about"
    }

    query_keywords = set(cleaned_input.split()) - common_words
    matched_keywords = set(cleaned_questions[best_match].split())

    # Reject questions with unmatched important keywords
    if not query_keywords.issubset(matched_keywords):
        return "Sorry, I don't have an answer to that question. Please ask me about topics in my FAQ dataset."

    if confidence < 0.35:
        return "Sorry, I don't have an answer to that question. Please ask me about AI, Python, technology, or computer science."

    return answers[best_match]
