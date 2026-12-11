#!/usr/bin/env python3
"""teigprobe.py - wie lange dauert ein Ring-All-Reduce? (Tag 7, NCA-AIIO zum Anfassen)"""
import argparse
import sys

p = argparse.ArgumentParser(description="Ring-All-Reduce abschätzen")
p.add_argument("--gb", type=float, required=True, help="Größe der Gradienten in GB")
p.add_argument("--gpus", type=int, required=True, help="Anzahl GPUs im Ring")
p.add_argument("--gbit", type=float, required=True, help="Bandbreite je GPU und Richtung in Gbit/s")
a = p.parse_args()

if a.gb <= 0 or a.gbit <= 0 or a.gpus < 2:
    print("Fehler: --gb und --gbit müssen größer 0 sein, --gpus mindestens 2", file=sys.stderr)
    sys.exit(1)

faktor = 2 * (a.gpus - 1) / a.gpus   # so oft geht jede Teigprobe über das Band
gesendet_gb = a.gb * faktor          # das sendet (und empfängt) jede GPU
gb_pro_s = a.gbit / 8                # Gbit/s in GB/s
sekunden = gesendet_gb / gb_pro_s

print(f"Ring mit {a.gpus} GPUs, {a.gb:g} GB Gradienten")
print(f"Faktor 2(n-1)/n: {faktor:.3f}")
print(f"Jede GPU sendet: {gesendet_gb:.2f} GB")
print(f"Bandbreite:      {a.gbit:g} Gbit/s = {gb_pro_s:g} GB/s")
print(f"Dauer:           {sekunden:.3f} s")
