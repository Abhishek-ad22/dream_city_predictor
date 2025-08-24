import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("dream_city_dataset.csv")

feature_cols = ["budget","tech","social","nature","workaholic","food","travel"]
X = df[feature_cols].astype(int)
le_city = LabelEncoder()
y = le_city.fit_transform(df["Dream City"].astype(str))

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
model = RandomForestClassifier(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print("Accuracy:", round(acc, 4))
print(classification_report(y_test, y_pred, target_names=le_city.classes_))

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(le_city, open("label_encoder.pkl", "wb"))
print("Saved model.pkl and label_encoder.pkl")