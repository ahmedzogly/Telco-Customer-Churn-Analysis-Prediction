# 📊 Telco Customer Churn Analysis & Prediction

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A comprehensive machine learning project to analyze and predict customer churn for a telecommunications company.

![Dashboard Preview](images/dashboard_preview.png)

---

## 🎯 Project Overview

Customer churn is a critical issue for telecom companies. This project aims to:
- Perform **Exploratory Data Analysis (EDA)** to understand churn patterns
- Build **Machine Learning models** to predict customer churn
- Create an **Interactive Dashboard** for business insights

---

## 📁 Dataset

- **Source**: [Kaggle - Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Records**: 7,043 customers
- **Features**: 21 attributes including demographics, services, and account information
- **Target**: Churn (Yes/No)

---

## 🔍 Key Findings

| Insight | Description |
|---------|-------------|
| 📉 Churn Rate | ~26.5% of customers churned |
| 📋 Contract Type | Month-to-month contracts have highest churn (~42%) |
| 💰 Monthly Charges | Higher charges correlate with higher churn |
| ⏱️ Tenure | New customers (< 12 months) are more likely to churn |

---

## 🤖 Model Performance

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | 0.80 | 0.66 | 0.54 | 0.59 | 0.84 |
| Random Forest | 0.79 | 0.64 | 0.47 | 0.54 | 0.82 |

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Matplotlib & Seaborn** - Data visualization
- **Scikit-learn** - Machine learning
- **Streamlit** - Interactive dashboard
- **Joblib** - Model serialization

---

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/telco-customer-churn-analysis.git
cd telco-customer-churn-analysis
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Run EDA Notebook
```bash
jupyter notebook notebooks/EDA_and_Modeling.ipynb
```

### Train Model
```bash
python src/train_model.py
```

### Launch Dashboard
```bash
streamlit run dashboard/churn_dashboard.py
```

---

## 📊 Project pictures
<img width="808" height="768" alt="Screenshot 2026-02-24 213457" src="https://github.com/user-attachments/assets/ba0b5e84-b898-4a15-b1b3-ea781654b7b8" />
<img width="1431" height="1075" alt="Screenshot 2026-02-24 213433" src="https://github.com/user-attachments/assets/a2d38ba0-a9d8-40f0-bd74-6a32514bfbc5" />
<img width="508" height="619" alt="Screenshot 2026-02-24 213406" src="https://github.com/user-attachments/assets/e61c5eb8-4f18-444d-aa74-974f60df3b70" />
<img width="1272" height="786" alt="Screenshot 2026-02-24 213343" src="https://github.com/user-attachments/assets/7f84c071-2a35-4ff1-bf6b-1f534f2253b1" />
<img width="678" height="757" alt="Screenshot 2026-02-24 213301" src="https://github.com/user-attachments/assets/f719f7b7-869d-4afd-aec1-07c82c533b52" />
<img width="1438" height="956" alt="Screenshot 2026-02-24 213224" src="https://github.com/user-attachments/assets/b681dbc2-44a7-4487-a2a2-73b3dd2566bb" />
<img width="631" height="742" alt="Screenshot 2026-02-24 213131" src="https://github.com/user-attachments/assets/29b45c7b-e4d4-4072-8d83-424640316307" />
<img width="1023" height="933" alt="Screenshot 2026-02-24 213059" src="https://github.com/user-attachments/assets/3a677e73-8b6b-46b8-957e-01917c67a102" />
