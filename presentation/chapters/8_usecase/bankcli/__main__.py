from __future__ import annotations
import sys
from .cli import build_parser
from .storage import Storage
from .ansi import C, color

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    st = Storage(args.db)
    try:
        args.func(args, st)
    except (KeyError, ValueError) as e:
        print(color(str(e), C.RED), file=sys.stderr)
        sys.exit(2)

if __name__ == "__main__":
    main()
