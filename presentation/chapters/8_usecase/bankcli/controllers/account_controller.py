from __future__ import annotations
from ..models import Account, gen_id
from ..storage import Storage
from ..services.balance import compute_balance

def create_account(st: Storage, name: str, owners: list[str], currency: str) -> Account:
    a = Account(id=gen_id("account"), name=name, owners=owners or [], currency=currency)
    st.add_account(a)
    return a

def list_accounts(st: Storage) -> list[Account]:
    return st.accounts()

def add_owner(st: Storage, aid: str, owner: str) -> None:
    acc = st.account(aid)
    if not acc:
        raise KeyError("account not found")
    if owner not in acc.owners:
        acc.owners.append(owner)
        st.update_account(acc.id, owners=acc.owners)

def remove_owner(st: Storage, aid: str, owner: str) -> None:
    acc = st.account(aid)
    if not acc:
        raise KeyError("account not found")
    if owner in acc.owners:
        acc.owners = [o for o in acc.owners if o != owner]
        st.update_account(acc.id, owners=acc.owners)

def show_account(st: Storage, aid: str):
    acc = st.account(aid)
    if not acc:
        raise KeyError("account not found")
    bal = compute_balance(st, acc.id)
    return acc, bal
