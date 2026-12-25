import os
import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

trees = int(os.getenv("N_TREES", "50"))
data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)
model = RandomForestClassifier(n_estimators=trees, random_state=42).fit(X_train, y_train)
print(f"trees={trees} accuracy={model.score(X_test, y_test):.3f}")
joblib.dump({"model": model, "labels": data.target_names.tolist()}, "model.pkl")
