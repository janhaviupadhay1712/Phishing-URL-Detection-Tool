import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

from feature_extraction import extract_features

# Load dataset

data = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

# Ensure label is integer
data["label"] = data["label"].astype(int)


# Feature extraction

X = data["url"].apply(extract_features).tolist()
y = data["label"]


# Train-test split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# CREATE MODEL (IMPORTANT)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# Train model

model.fit(X_train, y_train)


# Evaluate model

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy * 100)


# SAVE MODEL (LAST STEP)

joblib.dump(model, "phishing_model.joblib")
print("Model trained and saved successfully")
