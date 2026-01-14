import re


def detect_priority(text: str) -> str:
    """Determine priority as LOW, MEDIUM or HIGH from free text.

    Heuristics used (simple, rule-based):
    - Count occurrences of strong (high), medium and weak (low) keywords with weights
    - Add weight for exclamation marks and many ALL-CAPS words
    - Thresholds map score -> HIGH / MEDIUM / LOW

    Returns uppercase string: 'HIGH' | 'MEDIUM' | 'LOW'
    """
    if not text or not text.strip():
        return "LOW"

    t = text.lower()

    # expanded keyword lists to better capture urgent scenarios
    high_kw = [
        "angry", "fraud", "scam", "fraudulent", "sue", "refund", "threat", "unacceptable",
        "danger", "attack", "stolen", "urgent", "security", "breach", "overheated", "smoke",
        "fire", "safety", "recall", "outage", "down", "data loss", "data-loss", "lost", "missing",
        "suspended", "locked", "critical", "emergency", "immediately", "recall"
    ]

    med_kw = [
        "delay", "bad", "problem", "error", "broken", "late", "incorrect", "issue", "failure",
        "disappointed", "refund", "charge", "unauthorized"
    ]

    low_kw = ["help", "question", "inquiry", "info", "clarify", "suggestion", "request", "how", "where"]

    score = 0

    # weighted keyword counts
    for kw in high_kw:
        score += 3 * t.count(kw)
    for kw in med_kw:
        score += 2 * t.count(kw)
    for kw in low_kw:
        score += 1 * t.count(kw)

    # punctuation signals urgency
    exclaims = text.count("!")
    score += exclaims * 1

    # many ALL CAPS words => stronger signal
    caps = re.findall(r"\b([A-Z]{2,})\b", text)
    if len(caps) >= 2:
        score += 2
    elif len(caps) == 1:
        score += 1

    # detect explicit phrases and patterns that indicate high severity
    if re.search(r"\b(security breach|data loss|safety issue|safety hazard|risk of fire|fire hazard)\b", t):
        score += 4

    if re.search(r"\b(can(?:'t| not) access|cannot access|unable to access|lost access|account access)\b", t):
        score += 3

    # detect monetary amounts and urgent charging language (large charges are high severity)
    money = re.search(r"\$\s?([\d,]+)", text)
    if money:
        # parse amount removing commas
        amt = money.group(1).replace(',', '')
        try:
            val = int(amt)
            if val >= 1000:
                score += 4
            else:
                score += 2
        except Exception:
            score += 2

    # adjust based on length/negation: very short messages with strong words -> amplify
    words = re.findall(r"\w+", text)
    if len(words) <= 10 and any(w in t for w in high_kw):
        score += 2

    # boost if specific high keywords exist
    for kw in high_kw:
        if kw in t:
            score += 2

    for kw in med_kw:
        if kw in t:
            score += 1

    # thresholds (tuned)
    if score >= 5:
        return "HIGH"
    elif score >= 2:
        return "MEDIUM"
    return "LOW"
