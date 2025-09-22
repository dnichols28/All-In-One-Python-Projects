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

# Section 3: NLP Utilities
def extract_keywords(text):
    """Extract keywords from user input."""
    doc = nlp(text)
    return [token.text.lower() for token in doc if token.pos_ in ["NOUN", "PROPN"]]

def detect_subject(text):
    """Guess subject (math, science, history) based on keywords."""
    keywords = extract_keywords(text)
    if any(k in keywords for k in ["equation", "algebra", "math", "formula"]):
        return "math"
    elif any(k in keywords for k in ["plant", "photosynthesis", "science", "gas"]):
        return "science"
    elif any(k in keywords for k in ["war", "president", "history", "revolution"]):
        return "history"
    return None
# Section 4: Revision Helper
def provide_notes(subject):
    """Give study notes or summaries for a subject."""
    if subject in notes:
        summary = summarizer(notes[subject], max_length=50, min_length=20, do_sample=False)
        return f"📘 Notes on {subject.capitalize()}:\n{summary[0]['summary_text']}"
    return "Sorry, I don't have notes on that subject yet."
# Section 5: Q&A + Exam Prep
def answer_question(user_input):
    """Use QA model to answer based on stored notes."""
    subject = detect_subject(user_input)
    if subject and subject in notes:
        result = qa_model(question=user_input, context=notes[subject])
        return f"🤔 Answer: {result['answer']}"
    return "I'm not sure, could you rephrase your question?"

def quiz_student(subject):
    """Ask a random quiz question from flashcards."""
    if subject in flashcards:
        question, answer = random.choice(list(flashcards[subject].items()))
        return question, answer
    return None, None
# Section 6: Personalized Study Feedback
def give_feedback(user_input):
    """Basic grammar feedback to improve clarity."""
    blob = TextBlob(user_input)
    if blob.detect_language() == "en" and len(blob.correct().words) < len(blob.words):
        return f"✍️ Suggestion: Did you mean '{blob.correct()}'?"
    return "✅ Your input looks good!"
# Section 7: Interactive Chatbot Loop
def start_study_buddy():
    print("👋 Hi! I'm your AI Study Buddy. Ask me for notes, quiz prep, or explanations. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("📚 Good luck with your studies! Goodbye!")
            break

        if "note" in user_input.lower():
            subject = detect_subject(user_input)
            print(provide_notes(subject))
        elif "quiz" in user_input.lower():
            subject = detect_subject(user_input)
            q, a = quiz_student(subject)
            if q:
                print(f"❓ {q}")
                user_ans = input("Your Answer: ")
                if user_ans.strip().lower() == a.lower():
                    print("✅ Correct!")
                else:
                    print(f"❌ Incorrect. The correct answer is: {a}")
            else:
                print("I don't have quiz questions for that subject.")
        elif "?" in user_input:
            print(answer_question(user_input))
        else:
            print(give_feedback(user_input))

# Run chatbot
if __name__ == "__main__":
    start_study_buddy()
