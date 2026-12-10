# regel.py – die Regel des Meisters: Ist die Ziffer eine Eins?
import sys

from sklearn.datasets import load_digits

zettel = load_digits()
andere = int(sys.argv[1])


def ist_eins(bild):
    # Regel: Eine Eins ist ein Strich durch die Mitte.
    # Mitte = Zeilen 2 bis 5, Spalten 3 und 4; Tinte geht von 0 bis 16.
    mitte = bild[2:6, 3:5].mean()
    return mitte > 6.5


richtig = 0
gesamt = 0
for bild, ziffer in zip(zettel.images, zettel.target):
    if ziffer not in (1, andere):
        continue
    gesamt += 1
    if ist_eins(bild) == (ziffer == 1):
        richtig += 1

print(f"Zettel mit 1 oder {andere}: {gesamt}")
print(f"richtig erkannt: {richtig} ({richtig / gesamt:.1%})")
