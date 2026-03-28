"""
Email Classifier Service
Keyword-based scoring + pattern detection
Supports English, Hindi, Hinglish
"""

import re
from models.schemas import Category

# ─── Keyword Banks ────────────────────────────────────────────────

URGENT_KEYWORDS = [
    # English
    "urgent", "asap", "immediately", "critical", "emergency",
    "down", "crash", "crashed", "broken", "outage", "breach",
    "hacked", "data loss", "production down", "fix now",
    "serious issue", "deadline", "overdue", "escalate",
    "revenue loss", "not responding", "server down",
    # Hindi / Hinglish
    "jaldi", "turant", "abhi", "bahut zaruri", "mushkil",
    "band ho gaya", "kaam nahi kar raha", "dikkat", "pareshaan",
    "naraaz", "nahi chal raha", "rukk gaya", "help chahiye abhi",
    "bohot important", "emergency hai"
]

SUPPORT_KEYWORDS = [
    # English
    "support", "help me", "cannot login", "can't login",
    "not working", "login issue", "forgot password",
    "reset password", "account locked", "access denied",
    "billing issue", "refund", "cancel subscription",
    "order not received", "transaction failed", "invoice",
    "how to", "unable to", "please assist", "facing issue",
    # Hindi / Hinglish
    "madad karo", "login nahi ho raha", "password bhul gaya",
    "kaise kare", "samajh nahi aaya", "problem aa rahi hai",
    "account band", "paise wapas", "order nahi aaya"
]

SPAM_KEYWORDS = [
    "you have won", "congratulations you", "claim your prize",
    "limited time offer", "act now", "click here to claim",
    "free money", "earn from home", "work from home earn",
    "casino", "lottery winner", "100% guaranteed",
    "no risk", "investment opportunity", "double your money",
    "weight loss", "miracle cure", "click below now",
    "unsubscribe", "this is not spam", "dear friend",
    "nigerian prince", "wire transfer"
]

NORMAL_KEYWORDS = [
    "team meeting", "lunch", "reminder", "fyi", "just wanted",
    "newsletter", "invitation", "schedule", "office update",
    "holiday", "announcement", "welcome aboard",
    "introduction", "follow up", "as discussed",
    "please find attached", "kind regards", "hope you are well"
]

# ─── Department Routing ───────────────────────────────────────────

DEPARTMENTS = {
    Category.urgent:  "Engineering / On-Call Team",
    Category.support: "Customer Support Team",
    Category.normal:  "General / Admin",
    Category.spam:    "Spam Filter — No Action Required"
}

# ─── Priority Scores (1–10) ───────────────────────────────────────

PRIORITY = {
    Category.urgent:  9,
    Category.support: 6,
    Category.normal:  3,
    Category.spam:    1
}

# ─── Auto-Reply Templates ─────────────────────────────────────────

REPLY_TEMPLATES = {
    Category.urgent: (
        "Dear {name},\n\n"
        "Thank you for reaching out. Your email has been flagged as "
        "URGENT and our on-call team has been immediately notified.\n\n"
        "A senior engineer will respond within 15 minutes. "
        "We sincerely apologize for the disruption.\n\n"
        "Ticket ID : #{ticket}\n"
        "Priority  : CRITICAL\n"
        "Assigned  : Engineering / On-Call Team\n\n"
        "Best regards,\nMailMind Support"
    ),
    Category.support: (
        "Dear {name},\n\n"
        "Thank you for contacting our support team. "
        "We have received your request and a ticket has been created.\n\n"
        "Ticket ID       : #{ticket}\n"
        "Expected reply  : 2–4 business hours\n"
        "Assigned team   : Customer Support\n\n"
        "You can also check our FAQ at: support.example.com\n\n"
        "Best regards,\nCustomer Support Team"
    ),
    Category.normal: (
        "Dear {name},\n\n"
        "Thank you for your email. "
        "We have received your message and will get back to you shortly.\n\n"
        "Reference: #{ticket}\n\n"
        "Best regards,\nAdmin Team"
    ),
    Category.spam: (
        "This email has been automatically identified as potential spam "
        "and flagged by our system.\n\n"
        "If this was a genuine message, please contact us directly at "
        "support@example.com with subject: NOT SPAM - #{ticket}"
    )
}


# ─── Classifier Functions ─────────────────────────────────────────

def clean(text: str) -> str:
    return re.sub(r'[^\w\s]', ' ', text.lower())


def score_keywords(text: str, keywords: list) -> int:
    score = 0
    for kw in keywords:
        if kw in text:
            # Longer phrases = higher weight
            score += len(kw.split()) * 2 + 1
    return score


def detect_spam_signals(subject: str, body: str) -> int:
    score = 0
    # ALL CAPS words in subject
    score += len(re.findall(r'\b[A-Z]{3,}\b', subject)) * 3
    # Multiple exclamation marks
    score += subject.count('!') * 4
    score += min(body.count('!'), 5) * 1
    # Suspicious URLs
    urls = re.findall(r'http\S+', body)
    if len(urls) > 2:
        score += 8
    # All caps ratio in body
    words = body.split()
    if words:
        caps_ratio = sum(1 for w in words if w.isupper()) / len(words)
        if caps_ratio > 0.3:
            score += 10
    return score


def detect_language(text: str) -> str:
    hindi_chars = re.findall(r'[\u0900-\u097F]', text)
    hindi_words = ["hai", "hain", "karo", "nahi", "mera", "aur",
                   "kya", "yeh", "woh", "jaldi", "turant", "madad"]
    hindi_word_count = sum(1 for w in hindi_words if w in text.lower())

    if len(hindi_chars) > 5:
        return "Hindi (Devanagari)"
    elif hindi_word_count >= 2:
        return "Hinglish"
    return "English"


def classify(sender: str, subject: str, body: str) -> dict:
    full_text = clean(subject + " " + body)

    # Raw scores
    scores = {
        "urgent":  score_keywords(full_text, URGENT_KEYWORDS),
        "support": score_keywords(full_text, SUPPORT_KEYWORDS),
        "normal":  score_keywords(full_text, NORMAL_KEYWORDS) + 3,
        "spam":    score_keywords(full_text, SPAM_KEYWORDS) + detect_spam_signals(subject, body)
    }

    # Boosters
    if any(w in subject.lower() for w in ["urgent", "asap", "critical", "emergency", "jaldi"]):
        scores["urgent"] += 20

    if any(d in sender.lower() for d in ["win", "prize", "lucky", "promo", "offer", "free"]):
        scores["spam"] += 15

    if "password" in full_text or "login" in full_text:
        scores["support"] += 10

    # Normalize to percentages
    total = sum(scores.values()) or 1
    pct = {k: round(v / total * 100, 1) for k, v in scores.items()}

    category = Category(max(scores, key=scores.get))
    confidence = round(scores[category.value] / total, 3)
    language = detect_language(subject + " " + body)

    return {
        "category": category,
        "confidence": confidence,
        "scores": pct,
        "department": DEPARTMENTS[category],
        "priority_score": PRIORITY[category],
        "language_detected": language
    }
