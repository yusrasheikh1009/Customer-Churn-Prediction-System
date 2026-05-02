import pandas as pd
import random

def simulate_monthly_behavior(df):

    new_data = df.copy()

    for i in range(len(new_data)):

        # simulate behavior change
        new_data.loc[i, "monthly_usage"] *= random.uniform(0.7, 1.2)
        new_data.loc[i, "support_tickets"] += random.choice([0,1])

        # churn drift simulation
        if random.random() < 0.05:
            new_data.loc[i, "churn"] = 1

    return new_data


if __name__ == "__main__":
    df = pd.read_csv("data/churn_data.csv")

    for month in range(1, 6):
        df = simulate_monthly_behavior(df)
        print(f"Month {month} simulated")

    df.to_csv("data/simulated_churn.csv", index=False)