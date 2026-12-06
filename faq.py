"""Retrieve answers from a curated, editable collection of library FAQs."""
import json
from pathlib import Path
import re
import unicodedata

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

FAQS = json.loads(Path(__file__).with_name("faqs.json").read_text(encoding="utf-8"))


def normalize(text):
    text = unicodedata.normalize("NFKC", text).casefold().replace("wi-fi", "wifi")
    return " ".join(re.findall(r"[a-z0-9]+", text))


questions = []
owners = []
for i, faq in enumerate(FAQS):
    for phrase in [faq["question"], *faq["aliases"]]:
        questions.append(normalize(phrase))
        owners.append(i)

words = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
chars = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
word_matrix = words.fit_transform(questions)
char_matrix = chars.fit_transform(questions)


def answer(question):
    if not isinstance(question, str) or not question.strip() or len(question) > 500:
        raise ValueError("Enter a question of 1 to 500 characters.")
    query = [normalize(question)]
    # TF-IDF rows have unit length, so the dot product gives cosine similarity.
    word_scores = (word_matrix @ words.transform(query).T).toarray().ravel()
    char_scores = (char_matrix @ chars.transform(query).T).toarray().ravel()
    scores = np.zeros(len(FAQS))
    np.maximum.at(scores, owners, 0.65 * word_scores + 0.35 * char_scores)
    best, second = np.argsort(-scores)[:2]
    if scores[best] < 0.24:
        return {"matched": False, "answer": "I couldn’t match that question. Try asking about loans, membership, printing or library hours."}
    if scores[best] - scores[second] < 0.045:
        return {"matched": False, "answer": "Which of these did you mean?",
                "suggestions": [FAQS[best]["question"], FAQS[second]["question"]]}
    faq = FAQS[best]
    return {"matched": True, "id": faq["id"], "answer": faq["answer"]}
