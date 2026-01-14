from services.emotion_detector import detect_priority

samples = [
    "My order is late",
    "I am so angry! I want a refund, this is unacceptable!",
    "Need help with my invoice",
    "Payment was charged twice, this is fraud",
    "The delivery was delayed by 2 weeks",
    "Just a question about product features",
    "WORST SERVICE EVER!!!",
]

for s in samples:
    print(repr(s), '->', detect_priority(s))
