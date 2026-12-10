# rack-rechner.py – passt die Ofenhalle in den Hausanschluss? Strom, Wärme, Höhe und Gewicht eines Racks prüfen
import argparse
import math
import sys

BTU_JE_KW = 3412.14  # 1 kW Wärme = 3412,14 BTU/h
RACK_HE = 48  # nutzbare Höheneinheiten; NVIDIA fordert mindestens 48 HE
RACK_LEER_KG = 158  # leerer Schrank, Durchschnitt laut NVIDIA (350 lb)
RACK_FLAECHE_M2 = 0.6 * 1.2  # Grundfläche 600 mm x 1200 mm (Mindestmaß laut NVIDIA)

p = argparse.ArgumentParser(description="Strom, Wärme, Höhe und Gewicht eines Racks prüfen")
p.add_argument("--server", type=int, required=True, help="Anzahl Server im Rack")
p.add_argument("--kw", type=float, required=True, help="höchste Leistung je Server in kW")
p.add_argument("--kg", type=float, required=True, help="Gewicht je Server in kg")
p.add_argument("--he", type=int, required=True, help="Höheneinheiten je Server")
p.add_argument("--budget-kw", type=float, required=True, help="Strom- und Kühlbudget des Racks in kW")
p.add_argument("--boden", type=float, required=True, help="zulässige Bodenlast in kg/m2")
a = p.parse_args()

if min(a.server, a.kw, a.kg, a.he, a.budget_kw, a.boden) <= 0:
    sys.exit("Fehler: Alle Werte müssen größer als 0 sein.")

kw = a.server * a.kw
btu = kw * BTU_JE_KW
he = a.server * a.he
kg = RACK_LEER_KG + a.server * a.kg
last = kg / RACK_FLAECHE_M2

print(f"Leistung:  {kw:.1f} kW von {a.budget_kw:.1f} kW Budget")
print(f"Wärme:     {btu:.0f} BTU/h")
print(f"Höhe:      {he} von {RACK_HE} HE")
print(f"Gewicht:   {kg:.0f} kg, Bodenlast {last:.0f} kg/m2 von {a.boden:.0f} kg/m2")

max_strom = math.floor(a.budget_kw / a.kw)
max_hoehe = RACK_HE // a.he
max_boden = math.floor((a.boden * RACK_FLAECHE_M2 - RACK_LEER_KG) / a.kg)
print(f"Höchstens: {max_strom} Server nach Strom, {max_hoehe} nach Höhe, {max(max_boden, 0)} nach Bodenlast")

fehler = 0
if kw > a.budget_kw:
    print("GRENZE: Leistung über dem Budget des Racks")
    fehler += 1
if he > RACK_HE:
    print("GRENZE: nicht genug Höheneinheiten")
    fehler += 1
if last > a.boden:
    print("GRENZE: Bodenlast überschritten")
    fehler += 1

if fehler:
    sys.exit(1)
print("Alle Grenzen eingehalten.")
