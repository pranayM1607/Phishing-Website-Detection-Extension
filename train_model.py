import os
import pickle
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# Current project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset path
DATASET_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "urldata.csv"
)

# Model output path
MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "random_forest_model.pkl"
)

print("Loading dataset...")

df = pd.read_csv(DATASET_PATH)

# Clean column names
df.columns = df.columns.str.strip()

print(f"Dataset Shape: {df.shape}")

# Features and target
X = df.drop(columns=["Label", "Domain"])

y = df["Label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Random Forest Model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(f"Accuracy: {accuracy * 100:.2f}%")

# Create models folder if missing
os.makedirs(
    os.path.dirname(MODEL_PATH),
    exist_ok=True
)

# Save model
with open(MODEL_PATH, "wb") as file:
    pickle.dump(model, file)

print(f"Model saved successfully at:")
print(MODEL_PATH)