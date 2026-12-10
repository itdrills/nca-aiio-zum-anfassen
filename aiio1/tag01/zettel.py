# zettel.py – einen handgeschriebenen Bestellzettel ansehen
import sys

from sklearn.datasets import load_digits

zettel = load_digits()
nummer = int(sys.argv[1])

print("Zettel insgesamt:", len(zettel.images))
print("Größe eines Zettels:", zettel.images[nummer].shape)
print("Darauf steht laut Meister:", zettel.target[nummer])
print(zettel.images[nummer].astype(int))
