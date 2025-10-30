from __future__ import annotations
from typing import List
from .ansi import C, color

def fmt_money(amount: float, currency: str = "EUR") -> str:
    s = f"{amount:,.2f} {currency}".replace(",", "_").replace(".", ",").replace("_", ".")
    if amount > 0:
        return color(s, C.GREEN)
    if amount < 0:
        return color(s, C.RED)
    return s

def print_table(rows: List[List[str]]):
    if not rows:
        return
    widths = [max(len(str(cell)) for cell in col) for col in zip(*rows)]
    for i, row in enumerate(rows):
        line = "  ".join(str(cell).ljust(widths[idx]) for idx, cell in enumerate(row))
        if i == 0:
            print(color(line, C.BOLD))
        else:
            print(line)
