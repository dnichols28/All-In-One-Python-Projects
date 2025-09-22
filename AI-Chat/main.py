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