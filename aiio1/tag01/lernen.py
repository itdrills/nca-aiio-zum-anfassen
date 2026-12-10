# lernen.py – der Lehrling lernt aus Beispielen (Entscheidungsbaum)
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

zettel = load_digits()
X_lern, X_test, y_lern, y_test = train_test_split(
    zettel.data, zettel.target, test_size=0.25, random_state=0
)
print("Lernzettel:", len(X_lern), "· Prüfzettel:", len(X_test))

baum = DecisionTreeClassifier(random_state=0)
baum.fit(X_lern, y_lern)

print("Regeln, die der Baum gelernt hat (nur die obersten Ebenen):")
print(export_text(baum, max_depth=2))
print("Blätter im Baum:", baum.get_n_leaves())
print(f"Treffer auf den Lernzetteln: {baum.score(X_lern, y_lern):.1%}")
print(f"Treffer auf den Prüfzetteln: {baum.score(X_test, y_test):.1%}")
