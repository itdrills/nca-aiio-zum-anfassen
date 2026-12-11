#!/usr/bin/env python3
"""checkpoint.py - wie lange steht das Training beim Checkpoint? (Tag 9, NCA-AIIO zum Anfassen)"""
import argparse
import sys

p = argparse.ArgumentParser(description="Checkpoint-Größe und Schreibzeit abschätzen")
p.add_argument("--mrd", type=float, required=True, help="Parameter in Milliarden")
p.add_argument("--byte", type=float, default=16, help="Byte je Parameter im Checkpoint (Voreinstellung 16)")
p.add_argument("--gbs", type=float, required=True, help="Schreibrate des Speichers in GB/s")
p.add_argument("--minuten", type=float, default=30, help="Abstand zwischen zwei Checkpoints in Minuten")
a = p.parse_args()

if a.mrd <= 0 or a.byte <= 0 or a.gbs <= 0 or a.minuten <= 0:
    print("Fehler: alle Werte müssen größer 0 sein", file=sys.stderr)
    sys.exit(1)

groesse_gb = a.mrd * a.byte            # Milliarden x Byte = GB
sekunden = groesse_gb / a.gbs          # so lange steht das Training still
rechnen = a.minuten * 60               # so lange wird zwischen zwei Checkpoints gerechnet
anteil = sekunden / (rechnen + sekunden) * 100

print(f"Checkpoint:  {a.mrd:g} Mrd. Parameter x {a.byte:g} Byte = {groesse_gb:g} GB")
print(f"Schreibrate: {a.gbs:g} GB/s")
print(f"Stillstand:  {sekunden:.1f} s je Checkpoint")
print(f"Anteil:      {anteil:.1f} % der Zeit bei einem Checkpoint alle {a.minuten:g} min")
