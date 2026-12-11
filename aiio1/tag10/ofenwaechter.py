#!/usr/bin/env python3
"""Ofenwächter: liest die Temperatursensoren eines BMC per IPMI und meldet das
Ergebnis als Exit-Code (0 = OK, 1 = WARNUNG, 2 = KRITISCH, 3 = UNBEKANNT).
Das Passwort kommt aus der Umgebungsvariablen IPMI_PASSWORD (ipmitool -E)."""
import argparse
import subprocess
import sys

p = argparse.ArgumentParser(description="Temperaturen eines BMC prüfen")
p.add_argument("--bmc", required=True, help="Name oder Adresse des BMC")
p.add_argument("--user", required=True, help="IPMI-Benutzer")
p.add_argument("--warn", type=float, default=80, help="Warnschwelle in °C")
p.add_argument("--krit", type=float, default=87, help="kritische Schwelle in °C")
a = p.parse_args()

befehl = ["ipmitool", "-I", "lanplus", "-C", "3", "-H", a.bmc, "-U", a.user,
          "-E", "-c", "sdr", "type", "Temperature"]
try:
    r = subprocess.run(befehl, capture_output=True, text=True, timeout=30)
except subprocess.TimeoutExpired:
    print(f"UNBEKANNT: {a.bmc} antwortet nicht (Zeitüberschreitung)")
    sys.exit(3)
if r.returncode != 0 or not r.stdout.strip():
    print(f"UNBEKANNT: ipmitool rc={r.returncode}: {r.stderr.strip()}")
    sys.exit(3)

ergebnis = 0
for zeile in r.stdout.strip().splitlines():
    name, wert, einheit, status = zeile.split(",")[:4]
    grad = float(wert)
    if grad >= a.krit:
        stufe, code = "KRITISCH", 2
    elif grad >= a.warn:
        stufe, code = "WARNUNG", 1
    else:
        stufe, code = "OK", 0
    print(f"{stufe:9} {name:12} {grad:5.1f} °C  (BMC meldet: {status})")
    ergebnis = max(ergebnis, code)

sys.exit(ergebnis)
