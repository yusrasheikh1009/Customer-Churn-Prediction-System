import numpy as np
import pandas as pd

np.random.seed(42)

n = 5000

df = pd.DataFrame({
    "tenure": np.random.randint(1, 72, n),
    "monthly_usage": np.random.randint(1, 200, n),
    "billing_amount": np.random.randint(300, 5000, n),
    "support_tickets": np.random.randint(0, 20, n),
    "login_count": np.random.randint(0, 30, n),
    "is_autopay": np.random.randint(0, 2, n),
    "nps_score": np.random.randint(1, 10, n)
})

# ENGINEERED FEATURES
df["usage_per_tenure"] = df["monthly_usage"] / (df["tenure"] + 1)
df["support_intensity"] = df["support_tickets"] * 2

# CHURN LOGIC (SIMULATION — REALISTIC)
df["churn"] = (
    (df["monthly_usage"] < 20).astype(int) +
    (df["support_tickets"] > 10).astype(int) +
    (df["billing_amount"] > 3000).astype(int) +
    (df["nps_score"] < 5).astype(int)
)

df["churn"] = (df["churn"] >= 2).astype(int)

df.to_csv("data/churn_data.csv", index=False)

print("Dataset created successfully:", df.shape)