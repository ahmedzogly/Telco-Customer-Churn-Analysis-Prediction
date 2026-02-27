import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Telco Churn Dashboard", layout="wide")

# تحميل البيانات والنموذج
@st.cache_data
def load_data():
    df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
    return df

df = load_data()

st.title("📊 Telco Customer Churn Dashboard")

# الشريط الجانبي
st.sidebar.header("Options")
if st.sidebar.button('Show Raw Data'):
    st.write(df.head())

# رسوم بيانية سريعة
col1, col2 = st.columns(2)

with col1:
    st.subheader("Churn Distribution")
    fig, ax = plt.subplots()
    df['Churn'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=ax, colors=['#66b3ff','#99ff99'])
    st.pyplot(fig)

with col2:
    st.subheader("Churn by Contract Type")
    fig, ax = plt.subplots()
    sns.countplot(data=df, x='Contract', hue='Churn', ax=ax)
    st.pyplot(fig)

st.sidebar.markdown("---")
st.sidebar.info("This dashboard uses a Logistic Regression model to analyze customer churn.")