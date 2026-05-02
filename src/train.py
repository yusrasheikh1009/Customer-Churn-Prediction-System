import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from xgboost import XGBClassifier
import joblib

# LOAD DATA
df = pd.read_csv("data/churn_data.csv")

# FEATURES
X = df.drop("churn", axis=1)
y = df["churn"]

# SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# MODEL
model = XGBClassifier(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.1,
    subsample=0.8
)

model.fit(X_train, y_train)

# PREDICT
pred = model.predict(X_test)

print("\n📊 MODEL PERFORMANCE:\n")
print(classification_report(y_test, pred))

# SAVE MODEL
joblib.dump(model, "models/churn_model.pkl")

print("\n✅ Model saved successfully!")