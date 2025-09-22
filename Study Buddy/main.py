# Section 1: Setup & Imports
import random
import re
import spacy
from textblob import TextBlob
from transformers import pipeline

# Load NLP models
nlp = spacy.load("en_core_web_sm")
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
qa_model = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

print("✅ Study Buddy ready!")

# Section 2: Knowledge Base (Study Data)
notes = {
    "math": "In algebra, variables represent numbers. The quadratic formula is x = (-b ± √(b²-4ac)) / 2a.",
    "science": "Photosynthesis is the process by which plants make food using sunlight, water, and carbon dioxide.",
    "history": "The American Revolution began in 1775 and ended in 1783 with independence from Britain."
}

flashcards = {
    "math": {"What is 2+2?": "4", "What is the square root of 16?": "4"},
    "science": {"What gas do plants release during photosynthesis?": "Oxygen"},
    "history": {"Who was the first president of the USA?": "George Washington"}
}
