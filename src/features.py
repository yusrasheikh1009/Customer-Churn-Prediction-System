def create_features(df):
    df = df.copy()

    df["usage_per_tenure"] = df["monthly_usage"] / (df["tenure_months"] + 1)
    df["support_intensity"] = df["support_tickets"] * df["login_count"]
    df["risk_score"] = (
        (df["support_tickets"] > 3).astype(int) +
        (df["nps_score"] < 5).astype(int) +
        (df["monthly_usage"] < 20).astype(int)
    )

    return df