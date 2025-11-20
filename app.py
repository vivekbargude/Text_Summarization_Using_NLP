import streamlit as st
import nltk
import heapq
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# ✅ Download required NLTK resources (only first run)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# ✅ Custom Text Summarizer Function
def summarize_text(text, num_sentences=3):
    text_clean = re.sub(r'\s+', ' ', text)
    sentences = sent_tokenize(text_clean)

    stop_words = set(stopwords.words('english'))
    words = word_tokenize(text_clean.lower())

    word_freq = {}
    for word in words:
        if word not in stop_words and word.isalpha():
            word_freq[word] = word_freq.get(word, 0) + 1

    max_freq = max(word_freq.values()) if word_freq else 1
    for word in word_freq:
        word_freq[word] /= max_freq

    sentence_scores = {}
    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    summary_sentences = heapq.nlargest(num_sentences, sentence_scores, key=sentence_scores.get)
    summary = ' '.join(summary_sentences)

    return summary

# ✅ Streamlit UI
st.title("📝 Simple Text Summarizer (Custom NLP Based)")
st.write("Enter your text below and get an extractive summary using word frequency scoring!")

input_text = st.text_area("Enter the text you want to summarize:", height=250)

# ✅ Replace Slider with Independent Buttons
st.write("**Select Summary Length:**")
col1, col2, col3 = st.columns(3)

summary = ""  # Default

if col1.button("Short"):
    summary = summarize_text(input_text, num_sentences=2)

if col2.button("Medium"):
    summary = summarize_text(input_text, num_sentences=4)

if col3.button("Long"):
    summary = summarize_text(input_text, num_sentences=6)

if summary:
    st.subheader("✅ Summary:")
    st.write(summary)
