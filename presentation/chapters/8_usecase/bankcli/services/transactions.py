from __future__ import annotations
from ..models import Transaction, gen_id, now_iso
from ..storage import Storage

def create_tx(storage: Storage, account: str, amount: float, actor: str, ttype: str, note: str | None):
    t = Transaction(
        id=gen_id("tx"),
        account_id=account,
        ttype=ttype,
        amount=float(amount),
        actor_person_id=actor,
        timestamp=now_iso(),
        note=note,
    )
    storage.add_transaction(t)
    return t
