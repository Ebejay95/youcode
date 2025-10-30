from __future__ import annotations
import argparse
import os
import sys

from .ansi import C, color
from .views import fmt_money, print_table
from .storage import Storage, DEFAULT_DB
from .logic import compute_balance
from .controllers.person_controller import create_person, list_persons, update_person, delete_person
from .controllers.account_controller import create_account, list_accounts, add_owner, remove_owner, show_account
from .controllers.tx_controller import deposit as ctrl_deposit, withdraw as ctrl_withdraw

def cmd_account_delete(args, st: Storage):
    st.delete_account(args.id)
    print(f"deleted account {color(args.id, C.CYAN)}")

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bankcli", description="JSON-basiertes Banking-CLI")
    p.add_argument("--db", default=os.environ.get("BANKCLI_DB", DEFAULT_DB), help=f"Pfad zur JSON-Datei (Default: {DEFAULT_DB})")

    sub = p.add_subparsers(dest="cmd", required=True)

    # person
    sp = sub.add_parser("person", help="Personen verwalten")
    sps = sp.add_subparsers(dest="sub", required=True)

    spc = sps.add_parser("create", help="Person anlegen")
    spc.add_argument("--name", required=True)
    spc.add_argument("--email")
    spc.set_defaults(func=cmd_person_create)

    spl = sps.add_parser("list", help="Personen auflisten")
    spl.set_defaults(func=cmd_person_list)

    spu = sps.add_parser("update", help="Person ändern")
    spu.add_argument("--id", required=True)
    spu.add_argument("--name")
    spu.add_argument("--email")
    spu.set_defaults(func=cmd_person_update)

    spd = sps.add_parser("delete", help="Person löschen")
    spd.add_argument("--id", required=True)
    spd.set_defaults(func=cmd_person_delete)

    # account
    sa = sub.add_parser("account", help="Konten verwalten")
    sas = sa.add_subparsers(dest="sub", required=True)

    sac = sas.add_parser("create", help="Konto anlegen")
    sac.add_argument("--name", required=True)
    sac.add_argument("--owner", action="append", help="Person-ID (mehrfach)")
    sac.add_argument("--currency", default="EUR")
    sac.set_defaults(func=cmd_account_create)

    sal = sas.add_parser("list", help="Konten auflisten")
    sal.set_defaults(func=cmd_account_list)

    sasw = sas.add_parser("show", help="Konto anzeigen")
    sasw.add_argument("--id", required=True)
    sasw.set_defaults(func=cmd_account_show)

    saar = sas.add_parser("add-owner", help="Besitzer hinzufügen")
    saar.add_argument("--id", required=True)
    saar.add_argument("--owner", required=True)
    saar.set_defaults(func=cmd_account_add_owner)

    sard = sas.add_parser("remove-owner", help="Besitzer entfernen")
    sard.add_argument("--id", required=True)
    sard.add_argument("--owner", required=True)
    sard.set_defaults(func=cmd_account_remove_owner)

    sadel = sas.add_parser("delete", help="Konto löschen")
    sadel.add_argument("--id", required=True)
    sadel.set_defaults(func=cmd_account_delete)

    # transactions
    sd = sub.add_parser("deposit", help="Einzahlen")
    sd.add_argument("--account", required=True)
    sd.add_argument("--amount", required=True, type=float)
    sd.add_argument("--actor", required=True)
    sd.add_argument("--note")
    sd.set_defaults(func=cmd_deposit)

    sw = sub.add_parser("withdraw", help="Abheben")
    sw.add_argument("--account", required=True)
    sw.add_argument("--amount", required=True, type=float)
    sw.add_argument("--actor", required=True)
    sw.add_argument("--note")
    sw.set_defaults(func=cmd_withdraw)

    stx = sub.add_parser("tx", help="Transaktionen")
    stxs = stx.add_subparsers(dest="sub", required=True)

    stxl = stxs.add_parser("list", help="Transaktionen eines Kontos")
    stxl.add_argument("--account", required=True)
    stxl.set_defaults(func=cmd_tx_list)

    # saldo
    ss = sub.add_parser("saldo", help="Saldo anzeigen")
    ss.add_argument("--account", required=True)
    ss.set_defaults(func=cmd_saldo)

    return p

# --- Command handlers ---

def cmd_person_create(args, st: Storage):
    p = create_person(st, args.name, args.email)
    print(f"created person {color(p.id, C.CYAN)}: {p.name}")

def cmd_person_list(args, st: Storage):
    persons = list_persons(st)
    rows = [["ID", "Name", "Email"]]
    for p in persons:
        rows.append([p.id, p.name, p.email or "-"])
    print_table(rows)

def cmd_person_update(args, st: Storage):
    update_person(st, args.id, args.name, args.email)
    print(f"updated person {color(args.id, C.CYAN)}")

def cmd_person_delete(args, st: Storage):
    delete_person(st, args.id)
    print(f"deleted person {color(args.id, C.CYAN)}")

def cmd_account_create(args, st: Storage):
    a = create_account(st, args.name, args.owner or [], args.currency)
    print(f"created account {color(a.id, C.CYAN)}: {a.name}")

def cmd_account_list(args, st: Storage):
    accounts = list_accounts(st)
    rows = [["ID", "Name", "Owners", "Currency", "Balance"]]
    for a in accounts:
        bal = compute_balance(st, a.id)
        rows.append([a.id, a.name, str(len(a.owners)), a.currency, fmt_money(bal, a.currency)])
    print_table(rows)

def cmd_account_show(args, st: Storage):
    try:
        acc, bal = show_account(st, args.id)
    except KeyError:
        print("account not found", file=sys.stderr)
        sys.exit(1)
    owners_str = ", ".join(
        f"{st.person(oid).name if st.person(oid) else oid}" for oid in acc.owners
    ) or "-"
    print(color(f"Account {acc.name} [{acc.id}]", C.BOLD))
    print(f"Owners   : {owners_str}")
    print(f"Currency : {acc.currency}")
    print(f"Balance  : {fmt_money(bal, acc.currency)}")

def cmd_account_add_owner(args, st: Storage):
    add_owner(st, args.id, args.owner)
    print(f"owner added to {color(args.id, C.CYAN)}")

def cmd_account_remove_owner(args, st: Storage):
    remove_owner(st, args.id, args.owner)
    print(f"owner removed from {color(args.id, C.CYAN)}")

def cmd_deposit(args, st: Storage):
    _, bal = ctrl_deposit(st, args.account, args.amount, args.actor, args.note)
    acc = st.account(args.account)
    print(f"deposit ok  new balance: {fmt_money(bal, acc.currency if acc else 'EUR')}")

def cmd_withdraw(args, st: Storage):
    _, bal = ctrl_withdraw(st, args.account, args.amount, args.actor, args.note)
    acc = st.account(args.account)
    print(f"withdrawal ok  new balance: {fmt_money(bal, acc.currency if acc else 'EUR')}")

def cmd_tx_list(args, st: Storage):
    acc = st.account(args.account)
    if not acc:
        print("account not found", file=sys.stderr)
        sys.exit(1)
    txs = st.transactions_by_account(acc.id)
    rows = [["Date", "Type", "Amount", "Actor", "Note", "Balance"]]
    running = 0.0
    for t in txs:
        if t.ttype == "deposit":
            running += t.amount
        else:
            running -= t.amount
        actor = st.person(t.actor_person_id)
        rows.append([
            t.timestamp,
            ("+" if t.ttype == "deposit" else "-"),
            fmt_money(t.amount if t.ttype == "deposit" else -t.amount, acc.currency),
            actor.name if actor else t.actor_person_id,
            t.note or "-",
            fmt_money(running, acc.currency),
        ])
    print(color(f"Transactions for {acc.name} [{acc.id}]", C.BOLD))
    print_table(rows)

def cmd_saldo(args, st: Storage):
    acc = st.account(args.account)
    if not acc:
        print("account not found", file=sys.stderr)
        sys.exit(1)
    bal = compute_balance(st, acc.id)
    print(fmt_money(bal, acc.currency))
