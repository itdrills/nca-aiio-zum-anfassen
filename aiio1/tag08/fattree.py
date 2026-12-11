#!/usr/bin/env python3
"""fattree.py - Switches für ein zweistufiges Fat-Tree-Netz zählen (Tag 8, NCA-AIIO zum Anfassen)"""
import argparse
import math
import sys

p = argparse.ArgumentParser(description="zweistufiges, nicht überbuchtes Fat-Tree-Netz bemessen")
p.add_argument("--ports", type=int, required=True, help="Anschlüsse in Richtung GPUs (eine Karte je GPU)")
p.add_argument("--radix", type=int, default=64, help="Ports je Switch (Voreinstellung 64)")
a = p.parse_args()

if a.ports < 1 or a.radix < 2 or a.radix % 2 != 0:
    print("Fehler: --ports mindestens 1, --radix gerade und mindestens 2", file=sys.stderr)
    sys.exit(1)

halb = a.radix // 2              # je Leaf: halb nach unten, halb nach oben
grenze = a.radix * halb          # mehr passt in zwei Ebenen nicht

if a.ports > grenze:
    print(f"Fehler: {a.ports} Ports passen nicht in zwei Ebenen mit Radix {a.radix} "
          f"(höchstens {grenze}) - dritte Ebene nötig", file=sys.stderr)
    sys.exit(1)

leafs = math.ceil(a.ports / halb)
uplinks = leafs * halb           # nicht überbucht: so viele Kabel nach oben wie nach unten
spines = math.ceil(uplinks / a.radix)

print(f"Radix {a.radix}: je Leaf {halb} Ports nach unten, {halb} nach oben")
print(f"Grenze zweistufig: {grenze} Ports")
print(f"Leaf-Switches:     {leafs}")
print(f"Spine-Switches:    {spines}")
print(f"Kabel GPU-Leaf:    {a.ports}")
print(f"Kabel Leaf-Spine:  {uplinks}")
print(f"Switches gesamt:   {leafs + spines}")
