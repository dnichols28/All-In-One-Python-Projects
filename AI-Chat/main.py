import random
import re
import spacy
from transformers import pipeline

nlp = spacy.load("en_core_web_sm")
chatbot = pipeline("text-generation", model="gpt2")

learning_data = {
    "greetings": {
        "English": ["Hello!", "How are you?", "Good morning!"],
        "Spanish": ["¡Hola!", "¿Cómo estás?", "¡Buenos días!"]
    },
    "culture": {
        "English": "In the US, small talk is common before serious discussions.",
        "Spanish": "En España, la siesta es una tradición cultural importante."
    },
    "phrases": {
        "English": ["Could you help me, please?", "I would like some water."],
        "Spanish": ["¿Podría ayudarme, por favor?", "Quisiera un poco de agua."]
    }
}

def extract_keywords(user_input):
    """Extract important nouns and verbs from user input."""
    doc = nlp(user_input)
    return [token.text for token in doc if token.pos_ in ["NOUN", "VERB"]]

def detect_language_preference(user_input):
    """Simple rule-based detection of user’s target language."""
    if re.search(r"(español|Spanish|hola)", user_input, re.IGNORECASE):
        return "Spanish"
    return "English"