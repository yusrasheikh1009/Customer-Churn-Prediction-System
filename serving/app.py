import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
import time

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(page_title="Churn Predictor", layout="wide")

# =============================
# DARK THEME
# =============================
st.markdown("""
<style>
body {background-color: #0e1117; color: white;}
h1, h2, h3 {color: #00e5ff;}
.block-container {padding-top: 2rem;}
</style>
""", unsafe_allow_html=True)

st.title("📊 Customer Churn Predictor")

# =============================
# LOAD MODEL
# =============================
artifact = joblib.load("models/churn_model.pkl")
model = artifact["model"]
FEATURES = artifact["features"]

# =============================
# CUSTOMER LIST
# =============================
customer_list = [f"Customer_{i}" for i in range(1, 31)]

# =============================
# LAYOUT
# =============================
left, right = st.columns([1, 2])

# =============================
# LEFT: CONTROL PANEL
# =============================
with left:
    st.markdown("## 🎛 Control Panel")

    name = st.selectbox("Customer Name", customer_list)
    subscription = st.selectbox("Subscription", ["Basic", "Premium", "Enterprise"])

    tenure = st.slider("Tenure (months)", 1, 72, 10)
    usage = st.slider("Monthly Usage", 0, 200, 20)

    billing = st.slider("Billing Amount", 100, 5000, 1500)
    support = st.slider("Support Tickets", 0, 20, 2)

    login = st.slider("Login Count", 1, 100, 10)
    autopay = st.selectbox("Auto Pay", [0, 1])
    nps = st.slider("NPS Score", 1, 10, 7)

    predict_btn = st.button("🚀 Predict Churn", use_container_width=True)

# =============================
# RIGHT: PREDICTION PANEL
# =============================
with right:
    st.markdown("## 📊 Prediction Panel")

    if predict_btn:

        # Animation
        progress = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        # Input data
        input_df = pd.DataFrame([{
            "tenure_months": tenure,
            "monthly_usage": usage,
            "billing_amount": billing,
            "support_tickets": support,
            "login_count": login,
            "is_autopay": autopay,
            "nps_score": nps
        }])

        # Feature engineering
        input_df["usage_per_tenure"] = input_df["monthly_usage"] / (input_df["tenure_months"] + 1)
        input_df["support_intensity"] = input_df["support_tickets"] * input_df["login_count"]
        input_df["risk_score"] = ((input_df["support_tickets"] > 3).astype(int) + (input_df["nps_score"] < 5).astype(int))

        input_df = input_df.reindex(columns=FEATURES, fill_value=0)

        # Prediction
        prob = model.predict_proba(input_df)[0][1]

        # =============================
        # RESULT
        # =============================
        st.subheader("👤 Customer Overview")

        col1, col2 = st.columns(2)

        col1.write(f"**Name:** {name}")
        col1.write(f"**Subscription:** {subscription}")

        col2.write(f"**Churn Probability:** {prob*100:.2f}%")

        st.progress(float(prob))

        if prob > 0.6:
            st.error("🔴 High Risk Customer")
        elif prob > 0.3:
            st.warning("🟡 Medium Risk Customer")
        else:
            st.success("🟢 Low Risk Customer")

        # =============================
        # CHART
        # =============================
        fig = go.Figure()

        fig.add_bar(x=["Risk"], y=[prob], marker_color="#ff4b4b")
        fig.add_bar(x=["Safe"], y=[1 - prob], marker_color="#00ff88")

        fig.update_layout(
            plot_bgcolor="#0e1117",
            paper_bgcolor="#0e1117",
            font_color="white"
        )

        st.plotly_chart(fig, use_container_width=True)

        # =============================
        # INSIGHTS (FIXED)
        # =============================
        st.subheader("🧠 Insights")

        reasons = []

        if usage < 20:
            reasons.append("Low product usage ❌")
        if support > 5:
            reasons.append("High support issues ❌")
        if login < 5:
            reasons.append("Low engagement ❌")
        if nps < 6:
            reasons.append("Low satisfaction ❌")
        if autopay == 1:
            reasons.append("Auto-pay enabled 👍")

        if len(reasons) == 0:
            st.success("✅ Customer is stable with no major risk signals")
        else:
            for r in reasons:
                st.write(f"- {r}")

        # Extra intelligence
        if prob > 0.3 and len(reasons) == 0:
            st.info("⚠️ Model predicts moderate risk despite normal visible behavior")

        # =============================
        # ACTIONS
        # =============================
        st.subheader("💡 Recommended Actions")

        if prob > 0.6:
            st.write("- Offer discount 💰")
            st.write("- Assign support agent 📞")
            st.write("- Reduce pricing 💳")

        elif prob > 0.3:
            st.write("- Send engagement emails 📧")
            st.write("- Provide tutorials 📊")

        else:
            st.write("- Loyalty rewards ⭐")
            st.write("- Upsell premium 🚀")

    else:
        st.info("👉 Fill details on the left and click **Predict Churn**")