from __future__ import annotations
import json
import os
from dataclasses import asdict
from typing import Any, Dict, List, Optional

from .models import Person, Account, Transaction

DEFAULT_DB = ".bankcli.json"

class Storage:
    def __init__(self, path: str):
        self.path = path
        self._data: Dict[str, Any] = {"persons": {}, "accounts": {}, "transactions": {}}
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r", encoding="utf-8") as f:
                raw = json.load(f)
            self._data["persons"] = raw.get("persons", {})
            self._data["accounts"] = raw.get("accounts", {})
            self._data["transactions"] = raw.get("transactions", {})
        else:
            self._save()

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    # persons
    def add_person(self, p: Person):
        self._data["persons"][p.id] = asdict(p)
        self._save()

    def update_person(self, pid: str, **fields):
        p = self._data["persons"].get(pid)
        if not p:
            raise KeyError("person not found")
        if "name" in fields and fields["name"] is not None:
            p["name"] = fields["name"]
        if "email" in fields:
            p["email"] = fields["email"]
        self._save()

    def delete_person(self, pid: str):
        for t in self._data["transactions"].values():
            if t.get("actor_person_id") == pid:
                raise ValueError("person referenced by a transaction")
        for a in self._data["accounts"].values():
            if pid in a.get("owners", []):
                raise ValueError("person is owner of an account")
        if self._data["persons"].pop(pid, None) is None:
            raise KeyError("person not found")
        self._save()

    # accounts
    def add_account(self, a: Account):
        for oid in a.owners:
            if oid not in self._data["persons"]:
                raise ValueError(f"unknown owner: {oid}")
        self._data["accounts"][a.id] = asdict(a)
        self._save()

    def update_account(self, aid: str, **fields):
        acc = self._data["accounts"].get(aid)
        if not acc:
            raise KeyError("account not found")
        if "owners" in fields and fields["owners"] is not None:
            for oid in fields["owners"]:
                if oid not in self._data["persons"]:
                    raise ValueError(f"unknown owner: {oid}")
        acc.update({k: v for k, v in fields.items() if v is not None})
        self._save()

    def delete_account(self, aid: str):
        for t in self._data["transactions"].values():
            if t.get("account_id") == aid:
                raise ValueError("account has transactions")
        if self._data["accounts"].pop(aid, None) is None:
            raise KeyError("account not found")
        self._save()

    # transactions
    def add_transaction(self, t: Transaction):
        if t.account_id not in self._data["accounts"]:
            raise ValueError("unknown account")
        if t.actor_person_id not in self._data["persons"]:
            raise ValueError("unknown actor")
        if t.ttype not in ("deposit", "withdrawal"):
            raise ValueError("invalid transaction type")
        if t.amount <= 0:
            raise ValueError("amount must be > 0")
        self._data["transactions"][t.id] = asdict(t)
        self._save()

    # queries
    def persons(self) -> List[Person]:
        return [Person(**p) for p in self._data["persons"].values()]

    def accounts(self) -> List[Account]:
        return [Account(**a) for a in self._data["accounts"].values()]

    def person(self, pid: str) -> Optional[Person]:
        p = self._data["persons"].get(pid)
        return Person(**p) if p else None

    def account(self, aid: str) -> Optional[Account]:
        a = self._data["accounts"].get(aid)
        return Account(**a) if a else None

    def transactions_by_account(self, aid: str):
        ts = [Transaction(**t) for t in self._data["transactions"].values() if t.get("account_id") == aid]
        ts.sort(key=lambda x: x.timestamp)
        return ts
