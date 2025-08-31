import re

def clean_text(text: str) -> str:
    """
    Lowercase, remove URLs, @mentions, strip '#' (keep words), remove digits,
    remove punctuation/emojis, and normalize whitespace.
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|t\.co/\w+", " ", text)
    text = re.sub(r"@[\w_]+", " ", text)
    text = re.sub(r"#", " ", text)
    text = re.sub(r"\d+", " ", text)
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

if __name__ == "__main__":
    s = "RCB 4-0!! 🔥 Check https://t.co/abc #PlayBold @RCBTweets"
    out = clean_text(s)
    assert "rcb" in out and "playbold" in out and "http" not in out
    print("utils_text.py OK:", out)
