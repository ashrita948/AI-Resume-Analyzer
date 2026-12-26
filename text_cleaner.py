import re


def clean_text(text):
    text = text.lower()

    # Preserve technical symbols such as +, # and .
    text = re.sub(r"[^\w\s+#.]", " ", text)

    # Remove repeated spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()