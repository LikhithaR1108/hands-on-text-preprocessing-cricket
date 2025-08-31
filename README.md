# 🏏 Hands-On Text Preprocessing: Cricket vs News

A practical hands-on project comparing text preprocessing techniques on **Cricket Fan Tweets** (messy, informal) vs **Tech News** (formal, structured).

## Setup

1. Create a virtual environment:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Generate the Jupyter notebook:
```bash
python scripts/generate_notebook.py
```

4. Open the generated notebook:
   - In VS Code with Jupyter extension, or
   - Run: `jupyter notebook notebooks/01_text_preprocessing_cricket_vs_news.ipynb`

## What You'll Learn

The notebook covers essential text preprocessing techniques:

- **Cleaning**: Remove URLs, mentions, emojis, punctuation
- **Tokenization**: Split text into words and sentences
- **Stopword Removal**: Filter out common words
- **Lemmatization**: Reduce words to their base form
- **POS Tagging**: Identify parts of speech
- **POS Frequency Analysis**: Compare linguistic patterns

## Data Comparison

- **Cricket Tweets**: Noisy, informal, emotional, with emojis and hashtags
- **Tech News**: Formal, structured, professional language

This contrast helps understand how preprocessing affects different types of text data.
