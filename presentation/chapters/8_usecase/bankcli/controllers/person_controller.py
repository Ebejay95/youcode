from __future__ import annotations
from ..models import Person, gen_id
from ..storage import Storage

def create_person(st: Storage, name: str, email: str | None) -> Person:
    p = Person(id=gen_id("person"), name=name, email=email)
    st.add_person(p)
    return p

def list_persons(st: Storage) -> list[Person]:
    return st.persons()

def update_person(st: Storage, pid: str, name: str | None, email: str | None) -> None:
    st.update_person(pid, name=name, email=email)

def delete_person(st: Storage, pid: str) -> None:
    st.delete_person(pid)
