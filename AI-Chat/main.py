import random
import re
import spacy
from transformers import pipeline

nlp = spacy.load("en_core_web_sm")
chatbot = pipeline("text-generation", model="gpt2")