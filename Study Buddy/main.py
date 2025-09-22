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
