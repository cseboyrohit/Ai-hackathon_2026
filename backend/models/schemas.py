"""
Data models — Request & Response schemas
"""

from pydantic import BaseModel, EmailStr
from typing import Optional, Dict
from enum import Enum


class Language(str, Enum):
    english = "en"
    hindi = "hi"
    hinglish = "mix"


class Category(str, Enum):
    urgent = "urgent"
    support = "support"
    normal = "normal"
    spam = "spam"


class EmailRequest(BaseModel):
    sender: str
    subject: str
    body: str
    language: Optional[Language] = Language.english

    class Config:
        json_schema_extra = {
            "example": {
                "sender": "customer@gmail.com",
                "subject": "URGENT: Cannot login to account",
                "body": "Hi, I have been trying to login since yesterday but it keeps failing. Please help ASAP.",
                "language": "en"
            }
        }


class ClassificationResult(BaseModel):
    category: Category
    confidence: float
    scores: Dict[str, float]
    auto_reply: str
    department: str
    priority_score: int
    ticket_id: str
    language_detected: str


class EmailLog(BaseModel):
    id: int
    sender: str
    subject: str
    category: str
    priority_score: int
    ticket_id: str
    timestamp: str


class StatsResponse(BaseModel):
    total: int
    urgent: int
    support: int
    normal: int
    spam: int
    accuracy_note: str
