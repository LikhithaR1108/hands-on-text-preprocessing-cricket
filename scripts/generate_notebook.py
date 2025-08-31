import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()
cells = []

# Title
cells.append(nbf.v4.new_markdown_cell("# 🏏 Text Preprocessing Hands-On\n\nComparing **Cricket Fan Tweets** (messy) vs **Tech News** (formal)."))

# Imports & NLTK downloads
cells.append(nbf.v4.new_markdown_cell("## 1) Install & Imports"))
cells.append(nbf.v4.new_code_cell("""\
# If not installed: %pip install nltk spacy
import re, nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
try:
    nltk.download('averaged_perceptron_tagger_eng')
except:
    nltk.download('averaged_perceptron_tagger')
"""))

# Data
cells.append(nbf.v4.new_markdown_cell("## 2) Data Setup"))
cells.append(nbf.v4.new_code_cell("""\
cricket_tweets = [
    "RCB back on top! 4-0 streak 🔥🔥 #PlayBold",
    "Virat kohliii the GOATtt 🐐🙌 #RCBforever",
    "Omg 200+ runs 😭😭 what a chase!!!",
    "@RCBTweets we need more wickets pls 😡",
    "maxwellllll sixerrrr 💥💥💥 #IPL2025",
    "link: t.co/xyz123 RCB is ruling again!",
    "Arrey yaar, 5 catches dropped 🤦‍♂️🤦‍♀️ unbelievable!",
    "ABD ❤️ RCB 4everrr #12thManArmy",
    "Ticket prices are sooo high 1500rs 😭😭",
    "Salt 🔥🔥 unstoppable innings vs CSK lolllll",
    "Bowlers sleeping?? conceding 20 runs per over 🤯",
    "Trophy coming home this year 🏆 #EeSalaCupNamde"
]

tech_news = \"\"\"Apple announced its new AI-powered MacBooks in May 2025,
featuring the M5 chip with 20% faster performance,
an upgraded GPU for machine learning,
and improved battery life of up to 22 hours.
The devices will be available worldwide starting June 10, 2025.\"\"\"

print("Sample cricket tweet:", cricket_tweets[0])
print("Tech news snippet:", tech_news[:80], "...")
"""))

# Cleaning (import from utils + quick demo)
cells.append(nbf.v4.new_markdown_cell("## 3) Cleaning Functions"))
cells.append(nbf.v4.new_code_cell("""\
import sys, pathlib
ROOT = str(pathlib.Path().resolve().parents[0])  # parent of /notebooks is the project root
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
print("PYTHONPATH OK ->", ROOT)
"""))
cells.append(nbf.v4.new_code_cell("""\
from src.utils_text import clean_text

print("Before:", cricket_tweets[0])
print("After :", clean_text(cricket_tweets[0]))
"""))

# Apply cleaning
cells.append(nbf.v4.new_markdown_cell("## 4) Apply Cleaning"))
cells.append(nbf.v4.new_code_cell("""\
cleaned_tweets = [clean_text(t) for t in cricket_tweets]
cleaned_news = clean_text(tech_news)

print("Original tweet:", cricket_tweets[2])
print("Cleaned  tweet:", cleaned_tweets[2])
print()
print("Original news:", tech_news[:100], "...")
print("Cleaned  news:", cleaned_news[:100], "...")
"""))

# Tokenization
cells.append(nbf.v4.new_markdown_cell("## 5) Tokenization (NLTK)"))
cells.append(nbf.v4.new_code_cell("""\
tweet_tokens = [word_tokenize(t) for t in cleaned_tweets]
news_sentences = sent_tokenize(tech_news)
news_tokens = word_tokenize(cleaned_news)

print("Tweet tokens example:", tweet_tokens[0])
print("News sentences:", news_sentences)
print("News tokens:", news_tokens[:20])
"""))

# Stopwords
cells.append(nbf.v4.new_markdown_cell("## 6) Stopword Removal"))
cells.append(nbf.v4.new_code_cell("""\
stop_words = set(stopwords.words('english'))
tweets_no_stop = [[w for w in t if w not in stop_words] for t in tweet_tokens]
news_no_stop = [w for w in news_tokens if w not in stop_words]

print("Tweet without stopwords:", tweets_no_stop[0])
print("News without stopwords:", news_no_stop[:20])
"""))

# Lemmatization
cells.append(nbf.v4.new_markdown_cell("## 7) Lemmatization"))
cells.append(nbf.v4.new_code_cell("""\
lemma = WordNetLemmatizer()
tweets_lemmas = [[lemma.lemmatize(w) for w in t] for t in tweets_no_stop]
news_lemmas = [lemma.lemmatize(w) for w in news_no_stop]

print("Tweet lemmas:", tweets_lemmas[0])
print("News lemmas:", news_lemmas[:20])
"""))

# spaCy POS
cells.append(nbf.v4.new_markdown_cell("## 8) POS Tagging (spaCy)"))
cells.append(nbf.v4.new_code_cell("""\
import spacy, sys, subprocess
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    subprocess.run([sys.executable, "-m", "spacy", "download", "en_core_web_sm"], check=True)
    nlp = spacy.load("en_core_web_sm")

doc_tweets = nlp(" ".join(cricket_tweets))
doc_news = nlp(tech_news)

print("Tweet tokens with POS:")
for tok in doc_tweets[:30]:
    if tok.pos_ != "PUNCT":
        print(tok.text, "|", tok.pos_)

print("\\nNews tokens with POS:")
for tok in doc_news[:30]:
    if tok.pos_ != "PUNCT":
        print(tok.text, "|", tok.pos_)
"""))

# POS counts
cells.append(nbf.v4.new_markdown_cell("## 9) POS Frequency Counts"))
cells.append(nbf.v4.new_code_cell("""\
count_tweets = doc_tweets.count_by(spacy.attrs.POS)
count_news = doc_news.count_by(spacy.attrs.POS)

print("Tweets POS counts:")
for tag_id, count in count_tweets.items():
    print(doc_tweets.vocab[tag_id].text, "|", count)

print("\\nNews POS counts:")
for tag_id, count in count_news.items():
    print(doc_news.vocab[tag_id].text, "|", count)
"""))

# Wrap-up
cells.append(nbf.v4.new_markdown_cell("## 10) Wrap-Up\n- Cleaning, tokenization, stopwords, lemmatization, POS tagging.\n- Clear contrast: noisy tweets vs formal news."))

nb['cells'] = cells

# Write notebook
Path("notebooks").mkdir(parents=True, exist_ok=True)
out_path = Path("notebooks/01_text_preprocessing_cricket_vs_news.ipynb")
with out_path.open("w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Notebook written to:", out_path)
