import pandas as pd
import joblib
from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)
import matplotlib.pyplot as plt

from preprocess import clean_text


# Load dataset
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "data" / "emails.csv")

X = df["text"]
y_category = df["category"]
y_priority = df["priority"]


# Candidate models for comparison
def get_models():
    return {
        "LogisticRegression": Pipeline([
            ("tfidf", TfidfVectorizer(
                preprocessor=clean_text,
                ngram_range=(1, 2),
                max_features=5000
            )),
            ("classifier", LogisticRegression(max_iter=1000))
        ]),
        "MultinomialNB": Pipeline([
            ("tfidf", TfidfVectorizer(
                preprocessor=clean_text,
                ngram_range=(1, 2),
                max_features=5000
            )),
            ("classifier", MultinomialNB(alpha=0.5))
        ]),
        "LinearSVC": Pipeline([
            ("tfidf", TfidfVectorizer(
                preprocessor=clean_text,
                ngram_range=(1, 2),
                max_features=5000
            )),
            ("classifier", CalibratedClassifierCV(LinearSVC(random_state=42), cv=3))
        ])
    }


def evaluate_and_select_best(X, y, task_name):
    print("\n" + "=" * 60)
    print(f"MODEL COMPARISON FOR: {task_name.upper()}")
    print("=" * 60)

    # Use 5 folds (or min class count if smaller)
    min_class_samples = y.value_counts().min()
    n_splits = min(5, int(min_class_samples))
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)

    models = get_models()
    best_model_name = None
    best_model = None
    best_f1 = -1.0
    best_predictions = None

    for model_name, pipeline in models.items():
        preds = cross_val_predict(pipeline, X, y, cv=cv)
        acc = accuracy_score(y, preds)
        f1 = f1_score(y, preds, average="weighted", zero_division=0)

        print(f"-> {model_name:<20} | Accuracy: {acc*100:6.2f}% | Weighted F1: {f1*100:6.2f}%")

        if f1 > best_f1:
            best_f1 = f1
            best_model_name = model_name
            best_model = pipeline
            best_predictions = preds

    print("\n" + "-" * 60)
    print(f"WINNER for {task_name.upper()}: {best_model_name} (Weighted F1: {best_f1*100:.2f}%)")
    print("-" * 60)

    # Detailed Classification Report for Winner
    print("\nClassification Report (Best Model):")
    print(classification_report(y, best_predictions, zero_division=0))

    # Confusion Matrix for Winner
    labels = sorted(y.unique())
    cm = confusion_matrix(y, best_predictions, labels=labels)

    display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    display.plot(xticks_rotation=45)
    plt.title(f"{task_name.capitalize()} - Best Model ({best_model_name})")
    plt.tight_layout()
    plt.show()

    # Train winning model on full dataset and save
    models_dir = BASE_DIR / "models"
    models_dir.mkdir(exist_ok=True)

    best_model.fit(X, y)
    save_path = models_dir / f"{task_name}_model.pkl"
    joblib.dump(best_model, save_path)

    print(f"Saved best {task_name} model ({best_model_name}) to {save_path}\n")


# Run comparison and save best models
evaluate_and_select_best(X, y_category, "category")
evaluate_and_select_best(X, y_priority, "priority")