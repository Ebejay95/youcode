from __future__ import annotations
from ..storage import Storage
from ..services.transactions import create_tx
from ..services.balance import compute_balance

def deposit(st: Storage, account: str, amount: float, actor: str, note: str | None):
    t = create_tx(st, account, amount, actor, "deposit", note)
    bal = compute_balance(st, account)
    return t, bal

def withdraw(st: Storage, account: str, amount: float, actor: str, note: str | None):
    t = create_tx(st, account, amount, actor, "withdrawal", note)
    bal = compute_balance(st, account)
    return t, bal
