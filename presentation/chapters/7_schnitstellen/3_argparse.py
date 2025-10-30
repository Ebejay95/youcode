# file: cli_demo.py
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(prog="cli_demo", description="Einfache Prints abhängig von Args")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-q", "--quiet", action="store_true", help="nur Ergebnis ausgeben")
    group.add_argument("-v", "--verbose", action="store_true", help="Zusatzinfos ausgeben")

    sub = parser.add_subparsers(dest="cmd", required=True)

    p_hi = sub.add_parser("hi", help="Grüßen")
    p_hi.add_argument("-n", "--name", default="Benutzer", help="Name")

    p_bye = sub.add_parser("bye", help="Verabschieden")

    p_echo = sub.add_parser("echo", help="Text wiederholen")
    p_echo.add_argument("text")
    p_echo.add_argument("-t", "--times", type=int, default=1, help="Wiederholungen")
    p_echo.add_argument("-u", "--upper", action="store_true", help="Großschreiben")

    p_add = sub.add_parser("add", help="Zahlen addieren")
    p_add.add_argument("a", type=float)
    p_add.add_argument("b", type=float)

    args = parser.parse_args()

    def out(msg):
        if args.verbose:
            print(f"[cmd={args.cmd}] -> {msg}", file=sys.stderr)
        print(msg)

    if args.cmd == "hi":
        out(f"Hallo, {args.name}.")
    elif args.cmd == "bye":
        out("Tschüss.")
    elif args.cmd == "echo":
        txt = args.text.upper() if args.upper else args.text
        msg = "\n".join([txt] * max(1, args.times))
        out(msg if not args.quiet else msg)
    elif args.cmd == "add":
        res = args.a + args.b
        out(str(res) if args.quiet else f"Summe: {res}")

if __name__ == "__main__":
    main()


# python cli_demo.py hi -n Alice
# python cli_demo.py bye
# python cli_demo.py echo "hi" -t 3 -u
# python cli_demo.py add 2 3
# python cli_demo.py add 2 3 -q
# python cli_demo.py echo "dbg" -v
