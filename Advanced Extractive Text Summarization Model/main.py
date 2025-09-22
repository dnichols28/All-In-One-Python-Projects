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
def extract_features(sentences):
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf_vectorizer.fit_transform(sentences).toarray()

    sentence_lengths = np.array([[len(s.split())] for s in sentences])
    sentence_positions = np.array([[i / len(sentences)] for i in range(len(sentences))])

    named_entity_counts = []
    for sent in sentences:
        doc = nlp(sent)
        ner_count = len([ent for ent in doc.ents])
        named_entity_counts.append([ner_count])
    named_entity_counts = np.array(named_entity_counts)

    features = np.hstack([tfidf_matrix, sentence_lengths, sentence_positions, named_entity_counts])
    features = normalize(features, axis=0)

    return features

def cluster_sentences(features, num_clusters=5):
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    kmeans.fit(features)
    return kmeans.labels_, kmeans.cluster_centers_

def select_summary_sentences(sentences, features, labels, centers, num_sentences=5):
    summary = []
    for cluster_id in range(np.max(labels) + 1):
        cluster_indices = np.where(labels == cluster_id)[0]
        cluster_features = features[cluster_indices]
        cluster_center = centers[cluster_id]

        # Rank sentences in cluster by distance to center
        distances = np.linalg.norm(cluster_features - cluster_center, axis=1)
        top_idx = cluster_indices[np.argmin(distances)]
        summary.append((top_idx, sentences[top_idx]))

    # Sort selected sentences in original order
    summary.sort()
    return [s for i, s in summary[:num_sentences]]

def summarize_text(text, num_clusters=5, num_sentences=5):
    sentences = preprocess_text(text)
    if len(sentences) <= num_sentences:
        return sentences  # short input fallback

    features = extract_features(sentences)
    labels, centers = cluster_sentences(features, num_clusters)
    summary_sentences = select_summary_sentences(sentences, features, labels, centers, num_sentences)
    return summary_sentences

if __name__ == "__main__":
    print("Enter/paste your text below (end with Ctrl+D on Unix or Ctrl+Z on Windows):")
    import sys
    input_text = sys.stdin.read()

    summary = summarize_text(input_text, num_clusters=5, num_sentences=5)
    print("\n--- Summary ---\n")
    for sent in summary:
        print(f"- {sent}")
