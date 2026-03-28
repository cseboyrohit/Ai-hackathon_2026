"""
In-memory email log store
Replace with SQLite / PostgreSQL in production
"""

from datetime import datetime
from collections import Counter

_email_log = []
_counter = 0


def add_entry(sender: str, subject: str, category: str,
              priority: int, ticket_id: str) -> dict:
    global _counter
    _counter += 1
    entry = {
        "id": _counter,
        "sender": sender,
        "subject": subject,
        "category": category,
        "priority_score": priority,
        "ticket_id": ticket_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    _email_log.append(entry)
    return entry


def get_all() -> list:
    return list(reversed(_email_log))  # newest first


def get_stats() -> dict:
    if not _email_log:
        return {"total": 0, "urgent": 0, "support": 0,
                "normal": 0, "spam": 0,
                "accuracy_note": "No emails classified yet"}
    cats = Counter(e["category"] for e in _email_log)
    return {
        "total":   len(_email_log),
        "urgent":  cats.get("urgent", 0),
        "support": cats.get("support", 0),
        "normal":  cats.get("normal", 0),
        "spam":    cats.get("spam", 0),
        "accuracy_note": "Keyword-based classifier — upgrade to ML model for higher accuracy"
    }
