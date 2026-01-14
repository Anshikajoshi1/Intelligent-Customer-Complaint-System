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

    high_kw = ["angry", "fraud", "scam", "fraudulent", "sue", "refund", "threat", "unacceptable", "danger", "attack", "stolen"]
    med_kw = ["delay", "bad", "problem", "error", "broken", "late", "incorrect", "issue", "failure", "disappointed", "refund", "charge", "unauthorized"]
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
    score += exclaims

    # many ALL CAPS words => stronger signal
    caps = re.findall(r"\b([A-Z]{2,})\b", text)
    if len(caps) >= 2:
        score += 2
    elif len(caps) == 1:
        score += 1

    # adjust based on length/negation: very short messages with strong words -> amplify
    words = re.findall(r"\w+", text)
    if len(words) <= 6 and any(w in t for w in high_kw):
        score += 1

    # thresholds
    if score >= 4:
        return "HIGH"
    elif score >= 2:
        return "MEDIUM"
    return "LOW"
