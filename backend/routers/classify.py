"""
/api/classify  — POST
/api/emails    — GET  (log of all classified emails)
"""

from fastapi import APIRouter
from models.schemas import EmailRequest, ClassificationResult, EmailLog
from services.classifier import classify
from services.reply_generator import generate_reply
from utils.database import add_entry, get_all
from utils.ticket import generate_ticket
from typing import List

router = APIRouter()


@router.post("/classify", response_model=ClassificationResult)
def classify_email(email: EmailRequest):
    # 1. Classify
    result = classify(email.sender, email.subject, email.body)

    # 2. Generate ticket & reply
    ticket_id = generate_ticket()
    auto_reply = generate_reply(email.sender, result["category"], ticket_id)

    # 3. Log to store
    add_entry(
        sender=email.sender,
        subject=email.subject,
        category=result["category"].value,
        priority=result["priority_score"],
        ticket_id=ticket_id
    )

    return ClassificationResult(
        category=result["category"],
        confidence=result["confidence"],
        scores=result["scores"],
        auto_reply=auto_reply,
        department=result["department"],
        priority_score=result["priority_score"],
        ticket_id=ticket_id,
        language_detected=result["language_detected"]
    )


@router.get("/emails", response_model=List[EmailLog])
def get_emails():
    return get_all()
