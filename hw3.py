def analyze_sentence(sentence: str) -> dict:
    text = sentence.strip().split()
    words = len(text)
    uzun = max(text, key=lambda x: len(x))
    dot = 'False'
    if sentence.endswith("."):
        dot = "True"
    return {"words": words,
            "longest": uzun,
            "ends_with_dot": dot}

print(analyze_sentence("Python dasturi juda qulay va dasturchilarga yoqadi."))
# words=7 longest="dasturchilarga" ends_with_dot=True
