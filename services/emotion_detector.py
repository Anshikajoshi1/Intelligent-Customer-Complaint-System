def detect_priority(text):
    keywords = ["angry", "bad", "worst", "fraud", "delay"]
    for word in keywords:
        if word in text.lower():
            return "HIGH"
    return "MEDIUM"
