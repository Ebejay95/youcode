from __future__ import annotations
from dataclasses import dataclass
from typing import List

@dataclass
class Account:
    id: str
    name: str
    owners: List[str]
    currency: str = "EUR"
