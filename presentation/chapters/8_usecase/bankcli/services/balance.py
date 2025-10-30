from __future__ import annotations
from ..storage import Storage

def compute_balance(storage: Storage, aid: str) -> float:
    total = 0.0
    for t in storage.transactions_by_account(aid):
        if t.ttype == "deposit":
            total += t.amount
        elif t.ttype == "withdrawal":
            total -= t.amount
    return total
