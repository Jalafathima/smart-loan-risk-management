import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

data = {
    "income": [50000, 60000, 25000, 30000, 80000, 20000],
    "credit_score": [700, 750, 500, 580, 800, 450],
    "loan_amount": [20000, 15000, 10000, 12000, 25000, 8000],
    "dti": [20, 15, 50, 45, 10, 60],
    "default": [0, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[["income", "credit_score", "loan_amount", "dti"]]
y = df["default"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "loan_model.pkl")

print("Model Trained & Saved!")
