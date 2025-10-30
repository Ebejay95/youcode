from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class Transaction:
    id: str
    account_id: str
    ttype: str  # "deposit" | "withdrawal"
    amount: float
    actor_person_id: str
    timestamp: str  # ISO 8601
    note: Optional[str] = None
