"""
Ticket ID generator
Format: MM-XXXXXX  (e.g. MM-482931)
"""

import random
import string


def generate_ticket() -> str:
    suffix = ''.join(random.choices(string.digits, k=6))
    return f"MM-{suffix}"
