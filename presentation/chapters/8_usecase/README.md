pip install -e .

# Tests
python3 -m pip install -U pip
python3 -m pip install -e .
python3 -m pip install pytest
python3 -m pytest -q

# CLI Hilfe
bankcli --help



Personen anlegen und anzeigen
bankcli person create --name "Alice" --email alice@example.com
bankcli person create --name "Bob"
bankcli person list

Konto anlegen und anzeigen
bankcli account create --name "Haushalt" --owner "$PID_ALICE" --owner "$PID_BOB" --currency EUR
bankcli account list
AID=$(bankcli account list | awk 'NR==3 {print $1}')
bankcli account show --id "$AID"

Transaktionen
bankcli deposit  --account "$AID" --amount 500 --actor "$PID_ALICE" --note "Gehalt"
bankcli withdraw --account "$AID" --amount 75  --actor "$PID_BOB"   --note "Einkauf"
bankcli tx list  --account "$AID"
bankcli saldo    --account "$AID"

Owner verwalten
bankcli account remove-owner --id "$AID" --owner "$PID_BOB"
bankcli account add-owner    --id "$AID" --owner "$PID_BOB"

Fehlerfälle testen
bankcli saldo --account "does_not_exist"
bankcli deposit --account "$AID" --amount 0 --actor "$PID_ALICE"
bankcli withdraw --account "does_not_exist" --amount 10 --actor "$PID_ALICE"

Cleanup
rm -f "$BANKCLI_DB"


Damit kannst du alle Kernpfade (CRUD + Transaktionen + Validierungen) manuell nachvollziehen.
