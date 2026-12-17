import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Load Dataset
DATA_PATH = "Crop_recommendation.csv"
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(
        "Crop_recommendation.csv not found! Please download it from Kaggle "
        "and place it inside your SmartCropAI folder."
    )

df = pd.read_csv(DATA_PATH)
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Unique crops ({df['label'].nunique()}): {sorted(df['label'].unique())}\n")

# 2. Split Features (X) and Target (y)
FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
X = df[FEATURES]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Define 4 Beginner-Friendly ML Models to Compare
models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(max_iter=1000, random_state=42))
    ]),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "K-Nearest Neighbors": Pipeline([
        ("scaler", StandardScaler()),
        ("clf", KNeighborsClassifier(n_neighbors=5))
    ]),
    "Random Forest": RandomForestClassifier(n_estimators=150, random_state=42)
}

results = {}
best_model_name = None
best_accuracy = 0.0
best_model = None

print("Training and evaluating models...")
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds) * 100
    results[name] = acc
    print(f"  -> {name:22s}: {acc:.2f}%")
    if acc > best_accuracy:
        best_accuracy = acc
        best_model_name = name
        best_model = model

print(f"\nBest Model: {best_model_name} ({best_accuracy:.2f}%)")

# 4. Save the Best Model
joblib.dump(best_model, "crop_model.pkl")
print("Saved best model to crop_model.pkl")

# --- CHART 1: Model Accuracy Comparison ---
plt.figure(figsize=(8, 5))
names = list(results.keys())
scores = list(results.values())
colors = ["#6c757d", "#6c757d", "#6c757d", "#2e7d32"]
bars = plt.bar(names, scores, color=colors)
plt.ylim(80, 102)
plt.ylabel("Accuracy (%)")
plt.title("ML Model Accuracy Comparison — Smart Crop Recommendation")
for bar, score in zip(bars, scores):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.4,
             f"{score:.2f}%", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig("model_comparison.png", dpi=200)
plt.close()

# --- CHART 2: Confusion Matrix (Best Model) ---
y_pred_best = best_model.predict(X_test)
cm = confusion_matrix(y_test, y_pred_best, labels=sorted(y.unique()))
plt.figure(figsize=(11, 9))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Greens",
    xticklabels=sorted(y.unique()), yticklabels=sorted(y.unique())
)
plt.title(f"Confusion Matrix — {best_model_name} ({best_accuracy:.2f}%)")
plt.xlabel("Predicted Crop")
plt.ylabel("Actual Crop")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=200)
plt.close()

# --- CHART 3: Feature Importance (Random Forest) ---
rf_model = models["Random Forest"]
importances = rf_model.feature_importances_
order = np.argsort(importances)
plt.figure(figsize=(8, 5))
plt.barh([FEATURES[i] for i in order], importances[order], color="#2e7d32")
plt.xlabel("Importance Score")
plt.title("Which Soil & Weather Factors Matter Most? (Random Forest)")
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=200)
plt.close()

print("\nGenerated 3 charts for your PPT:")
print("  1. model_comparison.png")
print("  2. confusion_matrix.png")
print("  3. feature_importance.png")