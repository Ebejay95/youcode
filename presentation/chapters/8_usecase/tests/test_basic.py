import json
import pytest

from bankcli.storage import Storage
from bankcli.models import Person, Account, Transaction
from bankcli.logic import create_tx, compute_balance


# -----------------------------
# Helpers
# -----------------------------
def make_storage(tmp_path):
    db = tmp_path / ".bankcli.json"
    return Storage(str(db))


# -----------------------------
# Person: CRUD und Constraints
# -----------------------------
def test_person_crud_and_constraints(tmp_path):
    st = make_storage(tmp_path)

    # create
    p1 = Person(id="person_p1", name="Alice", email="a@example.com")
    st.add_person(p1)
    assert st.person("person_p1").name == "Alice"

    # update
    st.update_person("person_p1", name="Alice A.", email=None)
    p = st.person("person_p1")
    assert p.name == "Alice A."
    assert p.email is None

    # constraint: owner of account -> cannot delete
    a1 = Account(id="account_a1", name="Haushalt", owners=[p1.id])
    st.add_account(a1)
    with pytest.raises(ValueError, match="owner of an account"):
        st.delete_person("person_p1")

    # remove owner and then delete
    st.update_account("account_a1", owners=[])
    st.delete_person("person_p1")
    assert st.person("person_p1") is None


# -----------------------------
# Account: CRUD und Saldo
# -----------------------------
def test_account_crud_and_balance(tmp_path):
    st = make_storage(tmp_path)

    p1 = Person(id="p1", name="Alice")
    p2 = Person(id="p2", name="Bob")
    st.add_person(p1)
    st.add_person(p2)

    # create with multiple owners
    a1 = Account(id="a1", name="Gemeinsam", owners=[p1.id, p2.id], currency="EUR")
    st.add_account(a1)
    assert st.account("a1").name == "Gemeinsam"
    assert set(st.account("a1").owners) == {"p1", "p2"}

    # balance empty
    assert compute_balance(st, "a1") == pytest.approx(0.0)

    # transactions
    create_tx(st, "a1", 200.0, "p1", "deposit", "Gehalt")
    create_tx(st, "a1", 50.0, "p2", "withdrawal", "Einkauf")
    assert compute_balance(st, "a1") == pytest.approx(150.0)

    # cannot delete account with transactions
    with pytest.raises(ValueError, match="has transactions"):
        st.delete_account("a1")


# -----------------------------
# Transactions: Validierung
# -----------------------------
def test_transactions_validation(tmp_path):
    st = make_storage(tmp_path)

    p1 = Person(id="p1", name="Alice")
    st.add_person(p1)
    a1 = Account(id="a1", name="Konto", owners=[p1.id])
    st.add_account(a1)

    # unknown account
    with pytest.raises(ValueError, match="unknown account"):
        from bankcli.models import Transaction
        st.add_transaction(Transaction(
            id="t_bad1", account_id="nope", ttype="deposit",
            amount=10.0, actor_person_id="p1", timestamp="2025-01-01T00:00:00+00:00"
        ))

    # unknown actor
    with pytest.raises(ValueError, match="unknown actor"):
        from bankcli.models import Transaction
        st.add_transaction(Transaction(
            id="t_bad2", account_id="a1", ttype="deposit",
            amount=10.0, actor_person_id="ghost", timestamp="2025-01-01T00:00:00+00:00"
        ))

    # invalid type
    with pytest.raises(ValueError, match="invalid transaction type"):
        from bankcli.models import Transaction
        st.add_transaction(Transaction(
            id="t_bad3", account_id="a1", ttype="xfer",
            amount=10.0, actor_person_id="p1", timestamp="2025-01-01T00:00:00+00:00"
        ))

    # non-positive amount
    with pytest.raises(ValueError, match="amount must be > 0"):
        from bankcli.models import Transaction
        st.add_transaction(Transaction(
            id="t_bad4", account_id="a1", ttype="deposit",
            amount=0.0, actor_person_id="p1", timestamp="2025-01-01T00:00:00+00:00"
        ))

    # happy path
    t1 = create_tx(st, "a1", 100.0, "p1", "deposit", "start")
    assert t1.id
    assert compute_balance(st, "a1") == pytest.approx(100.0)


# -----------------------------
# Mehrere Konten und getrennte Saldos
# -----------------------------
def test_multiple_accounts_balances_isolated(tmp_path):
    st = make_storage(tmp_path)

    p = Person(id="p", name="User")
    st.add_person(p)
    a1 = Account(id="a1", name="K1", owners=[p.id])
    a2 = Account(id="a2", name="K2", owners=[p.id])
    st.add_account(a1)
    st.add_account(a2)

    create_tx(st, "a1", 100.0, "p", "deposit", None)
    create_tx(st, "a2", 50.0, "p", "deposit", None)
    create_tx(st, "a1", 20.0, "p", "withdrawal", None)

    assert compute_balance(st, "a1") == pytest.approx(80.0)
    assert compute_balance(st, "a2") == pytest.approx(50.0)


# -----------------------------
# JSON-Datei existiert und ist valide
# -----------------------------
def test_json_file_is_valid(tmp_path):
    st = make_storage(tmp_path)
    p = Person(id="p1", name="Alice")
    st.add_person(p)
    a = Account(id="a1", name="Haushalt", owners=[p.id])
    st.add_account(a)
    create_tx(st, "a1", 10.0, "p1", "deposit", "init")

    # load json
    with open(st.path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert "persons" in data and "accounts" in data and "transactions" in data
    assert "a1" in {acc["id"] for acc in data["accounts"].values()}
    assert len(data["transactions"]) == 1


# -----------------------------
# Personen-Löschung verhindert, wenn in Transaktionen referenziert
# -----------------------------
def test_person_delete_blocked_when_referenced_by_tx(tmp_path):
    st = make_storage(tmp_path)
    p = Person(id="p1", name="Alice")
    st.add_person(p)
    a = Account(id="a1", name="Haushalt", owners=[p.id])
    st.add_account(a)
    create_tx(st, "a1", 5.0, "p1", "deposit", None)

    with pytest.raises(ValueError, match="referenced by a transaction"):
        st.delete_person("p1")


# -----------------------------
# Accounts-Update: Owner-Validierung
# -----------------------------
def test_update_account_owner_validation(tmp_path):
    st = make_storage(tmp_path)
    p = Person(id="p1", name="Alice")
    st.add_person(p)
    a = Account(id="a1", name="Haushalt", owners=[p.id])
    st.add_account(a)

    # adding unknown owner fails
    with pytest.raises(ValueError, match="unknown owner"):
        st.update_account("a1", owners=["p1", "ghost"])

    # adding known owner succeeds
    p2 = Person(id="p2", name="Bob")
    st.add_person(p2)
    st.update_account("a1", owners=["p1", "p2"])
    assert set(st.account("a1").owners) == {"p1", "p2"}
