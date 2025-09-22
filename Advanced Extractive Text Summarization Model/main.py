import nltk
import numpy as np
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from nltk.tokenize import sent_tokenize
from sklearn.preprocessing import normalize

nlp = spacy.load("en_core_web_sm")

def preprocess_text(text):
    sentences = sent_tokenize(text)
    clean_sentences = [sent.strip() for sent in sentences if len(sent.strip()) > 20]
    return clean_sentences
