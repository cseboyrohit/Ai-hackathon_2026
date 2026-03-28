"""
Auto-Reply Generator Service
Generates contextual email replies based on category
"""

from models.schemas import Category
from services.classifier import REPLY_TEMPLATES


def generate_reply(sender: str, category: Category, ticket_id: str) -> str:
    name = sender.split("@")[0].replace(".", " ").replace("_", " ").title()
    template = REPLY_TEMPLATES[category]
    return template.format(name=name, ticket=ticket_id)
