import re

def clean_text(text: str) -> str:
    """Removes special characters, extra spaces, and normalizes text to lowercase."""
    if not text:
        return ""
    # Convert to lowercase
    text = text.lower()
    # Replace newlines and tabs with space
    text = re.sub(r'[\s+]', ' ', text)
    # Remove special punctuation but keep basic alphanumeric and spaces
    text = re.sub(r'[^a-zA-Z0-9\s.]', '', text)
    # Normalize multiple spaces down to single spaces
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def split_into_sentences(text: str) -> list:
    """Splits text by sentence boundaries to extract phrase chunks for granular matching."""
    cleaned = clean_text(text)
    # Split by periods and filter out empty strings
    sentences = [s.strip() for s in cleaned.split('.') if len(s.strip()) > 5]
    return sentences