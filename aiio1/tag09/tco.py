#!/usr/bin/env python3
"""tco.py - eigener GPU-Server oder Cloud? Kosten je genutzter GPU-Stunde (Tag 9, NCA-AIIO zum Anfassen)"""
import argparse
import sys

STUNDEN = 8760                         # Stunden in einem Jahr

p = argparse.ArgumentParser(description="TCO eines GPU-Servers gegen Cloud-Preis je GPU-Stunde")
p.add_argument("--preis", type=float, required=True, help="Kaufpreis je Server in Euro")
p.add_argument("--jahre", type=float, default=5, help="Nutzungsdauer in Jahren (Abschreibung)")
p.add_argument("--kw", type=float, required=True, help="Leistungsaufnahme je Server unter Last in kW")
p.add_argument("--pue", type=float, default=1.5, help="PUE des Rechenzentrums")
p.add_argument("--strom", type=float, required=True, help="Strompreis in Euro je kWh")
p.add_argument("--betrieb", type=float, default=10, help="Betrieb, Wartung, Fläche in Prozent des Kaufpreises je Jahr")
p.add_argument("--gpus", type=int, default=8, help="GPUs je Server")
p.add_argument("--auslastung", type=float, required=True, help="genutzter Anteil der Stunden in Prozent")
p.add_argument("--cloud", type=float, required=True, help="Cloud-Preis in Euro je GPU-Stunde")
a = p.parse_args()

if min(a.preis, a.jahre, a.kw, a.pue, a.strom, a.gpus, a.cloud) <= 0 or not 0 < a.auslastung <= 100 or a.betrieb < 0:
    print("Fehler: Werte müssen größer 0 sein, --auslastung zwischen 0 und 100", file=sys.stderr)
    sys.exit(1)

anteil = a.auslastung / 100
fix = a.preis / a.jahre + a.preis * a.betrieb / 100          # fällt an, ob der Server rechnet oder nicht
strom_voll = a.kw * a.pue * STUNDEN * a.strom                 # Strom, wenn er das ganze Jahr rechnet
gesamt = fix + strom_voll * anteil
gpu_stunden = a.gpus * STUNDEN * anteil
eigen = gesamt / gpu_stunden
cloud_jahr = gpu_stunden * a.cloud
cloud_voll = a.gpus * STUNDEN * a.cloud
if cloud_voll > strom_voll:
    schwelle = f"{fix / (cloud_voll - strom_voll) * 100:.1f} %"
else:
    schwelle = "nie (Strom allein teurer als die Cloud)"

print(f"Fixkosten je Jahr:      {fix:12,.0f} EUR (Abschreibung + Betrieb)")
print(f"Strom je Jahr:          {strom_voll * anteil:12,.0f} EUR bei {a.auslastung:g} % Auslastung")
print(f"Eigener Server je Jahr: {gesamt:12,.0f} EUR")
print(f"Genutzte GPU-Stunden:   {gpu_stunden:12,.0f}")
print(f"Eigen je GPU-Stunde:    {eigen:12.2f} EUR")
print(f"Cloud je GPU-Stunde:    {a.cloud:12.2f} EUR  (gleiche Stunden: {cloud_jahr:,.0f} EUR je Jahr)")
print(f"Gleichstand ab:         {schwelle} Auslastung")
