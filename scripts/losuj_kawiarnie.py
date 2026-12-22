"""Losuje kawiarnię z cafes.json.

Przykłady:
    python3 scripts/losuj_kawiarnie.py
    python3 scripts/losuj_kawiarnie.py --okazja randka --dzielnica Wola
"""
import argparse
import json
import random
from pathlib import Path

PLIK = Path(__file__).resolve().parent.parent / "cafes.json"
OKAZJE = ["spotkanie", "randka", "ksiazka", "laptop"]


def wybierz_pasujace(kawiarnie, okazja=None, dzielnica=None):
    """Zwraca widoczne w przewodniku kawiarnie, które spełniają kryteria."""
    return [
        k for k in kawiarnie
        if not k.get("hidden")
        and (okazja is None or okazja in k["tags"])
        and (dzielnica is None or dzielnica.lower() in k["district"].lower())
    ]


def opisz(k):
    """Składa opis kawiarni, pomijając pola, których nie znamy."""
    linie = [f"☕ {k['name']}", f"{k['district']}, {k['address']}"]
    godziny = k.get("hoursManual") or k.get("hoursOsm")
    if godziny:
        linie.append(f"Godziny: {godziny}")
    if k.get("order"):
        linie.append(f"Zamów: {k['order']}")
    linie += ["", k["note"], "", k["maps"]]
    return "\n".join(linie)


def main():
    parser = argparse.ArgumentParser(description="Losuje kawiarnię z przewodnika.")
    parser.add_argument("--okazja", choices=OKAZJE)
    parser.add_argument("--dzielnica", help="np. Wola albo Ochota")
    args = parser.parse_args()

    kawiarnie = json.loads(PLIK.read_text(encoding="utf-8"))
    pasujace = wybierz_pasujace(kawiarnie, args.okazja, args.dzielnica)
    if not pasujace:
        print("Nic nie pasuje. Spróbuj innej okazji albo dzielnicy.")
        return
    print(f"Pasujących kawiarni: {len(pasujace)}. Wylosowana:\n")
    print(opisz(random.choice(pasujace)))


if __name__ == "__main__":
    main()
