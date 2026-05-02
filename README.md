🏦 AI-Powered Customer Churn Prediction System

📌 Overview
This project is an AI-driven system designed to predict customer churn using Machine Learning techniques. It analyzes customer behavior such as usage patterns, billing activity, engagement, and support interactions to estimate the likelihood of a customer leaving the service.

The system simulates real-world churn analytics used by telecom companies, SaaS platforms, fintech firms, and subscription-based businesses to improve customer retention and maximize lifetime value.

🚀 Key Features
🔮 Customer churn prediction using Machine Learning
🤖 Classification models (Logistic Regression, Random Forest, XGBoost)
⚡ Real-time prediction via interactive Streamlit dashboard
📊 Visual insights with Plotly charts
🎨 Premium dark-themed UI (dashboard-style layout)
🧠 Feature-driven risk analysis (engagement, support, pricing)
📈 Customer risk segmentation (High / Medium / Low)
📉 Model evaluation metrics (Accuracy, Precision, Recall, F1, ROC-AUC)
🔄 End-to-end ML pipeline
📡 Ready for API deployment (FastAPI integration possible)

🔄 System Workflow
Data Generation → Data Cleaning → Feature Engineering → Model Training → Prediction → Evaluation → Visualization → Dashboard

Step-by-step:
Generate synthetic customer dataset
Clean and preprocess data
Perform feature engineering (engagement, risk score, support intensity)
Train ML classification models
Predict churn probability
Evaluate model performance
Generate visual insights
Display results in interactive dashboard

🧠 Tech Stack
Category        Tools Used
Programming     Python
Data Handling   Pandas, NumPy
Machine Learning Scikit-learn, XGBoost
Visualization   Matplotlib, Seaborn, Plotly
Dashboard       Streamlit
Model Saving    Joblib
Version Control Git & GitHub

🤖 Model Details

🔹 Models Used:
Logistic Regression
Random Forest Classifier
XGBoost Classifier

🔹 Why these models?
Logistic Regression → Baseline, interpretable
Random Forest → Handles non-linear patterns
XGBoost → High performance, industry-standard

🔹 Input Features:
Tenure (months)
Monthly Usage
Billing Amount
Support Tickets
Login Count
Auto Pay Status
NPS Score

🔹 Engineered Features:
Usage per Tenure
Support Intensity
Risk Score

🔹 Target:
Churn (0 = No, 1 = Yes)

📊 Outputs

✔ Model Performance:
Accuracy
Precision
Recall
F1 Score
ROC-AUC

✔ Dashboard Outputs:
📊 Churn probability (per customer)
📈 Risk visualization (bar chart)
🧠 Behavioral insights
💡 Business recommendations

📸 Output Screenshots

📊 Dashboard UI alt text
![alt text](<Screenshot 2026-05-02 142139.png>)

📈 Churn Risk Chart alt text
![alt text](<Screenshot 2026-05-02 142249.png>)

🖥️ Demo

Run the project:

python generate_data.py
python train.py

Run the dashboard:

streamlit run app.py

The dashboard will open in your browser:

http://localhost:8501

⚠️ Important Notes
Dataset is synthetically generated
Ensure dependencies are installed:
pip install -r requirements.txt

Model file is saved in /models
Outputs and logs can be stored in /outputs

📁 Project Structure

Customer-Churn-Prediction/
│
├── data/
│   └── churn_data.csv
│
├── models/
│   └── churn_model.pkl
│
├── outputs/
│
├── src/
│   └── train.py
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
└── .gitignore

▶️ How to Run

Step 1: Clone Repository
git clone <your-repo-link>
cd Customer-Churn-Prediction

Step 2: Create Virtual Environment
python -m venv venv

Step 3: Activate Environment

Windows
venv\Scripts\activate

Mac/Linux
source venv/bin/activate

Step 4: Install Dependencies
pip install -r requirements.txt

Step 5: Generate Dataset
python generate_data.py

Step 6: Train Model
python src/train.py

Step 7: Run Dashboard
streamlit run app.py

🎯 Conclusion

This project demonstrates how Machine Learning can be applied to predict customer churn and enable businesses to take proactive retention actions.

It provides hands-on experience in:
Data preprocessing
Feature engineering
Classification modeling
Model evaluation
Dashboard development
End-to-end ML pipeline building

👨‍💻 Author: 
Yusra Sheikh Ashfaq
