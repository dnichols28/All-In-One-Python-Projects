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

def generate_response(user_input, target_language="English"):
    # Extract keywords
    keywords = extract_keywords(user_input)

    # Generate AI-based response
    ai_response = chatbot(user_input, max_length=60, num_return_sequences=1)[0]['generated_text']

    # Blend cultural insights
    culture_tip = learning_data["culture"][target_language]

    return f"AI: {ai_response}\n\n💡 Cultural Tip: {culture_tip}\n🔑 Keywords: {', '.join(keywords)}"

def provide_feedback(user_input, target_language):
    """Give feedback on correctness and suggest improvements."""
    if target_language == "Spanish" and "gracias" not in user_input.lower():
        return "Try adding 'gracias' (thank you) to sound more polite."
    elif target_language == "English" and "please" not in user_input.lower():
        return "In English, adding 'please' makes requests sound more polite."
    else:
        return "Great job! Your sentence sounds natural."

# Section 6: Interactive Conversation Loop

def start_conversation():
    print("👋 Welcome to your AI Language Learning Companion!")
    print("You can practice English or Spanish. Type 'quit' to exit.\n")

    target_language = "English"  # default
    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("Goodbye! Keep practicing 🌍")
            break

        # Detect language preference
        target_language = detect_language_preference(user_input)

        # Generate AI response
        response = generate_response(user_input, target_language)

        # Provide feedback
        feedback = provide_feedback(user_input, target_language)

        print(response)
        print(f"📝 Feedback: {feedback}\n")

# Section 7: Run Program
if __name__ == "__main__":
    start_conversation()
