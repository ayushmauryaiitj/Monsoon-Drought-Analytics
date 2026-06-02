import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv("data/rainfall in india 1901-2015.csv")

# Remove null rows

df = df.dropna()

# Drought Label

threshold = df["ANNUAL"].quantile(0.25)

df["DROUGHT"] = np.where(
    df["ANNUAL"] < threshold,
    1,
    0
)

features = [
    "JAN","FEB","MAR","APR",
    "MAY","JUN","JUL","AUG",
    "SEP","OCT","NOV","DEC"
]

X = df[features]

y = df["DROUGHT"]

X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train,y_train)

pred = model.predict(X_test)

acc = accuracy_score(y_test,pred)

print("Accuracy:",acc)

joblib.dump(
    model,
    "models/drought_rf.pkl"
)

import matplotlib.pyplot as plt

importance = model.feature_importances_

feature_names = X.columns

plt.figure(figsize=(10,5))

plt.bar(feature_names, importance)

plt.title("Feature Importance")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/feature_importance.png")