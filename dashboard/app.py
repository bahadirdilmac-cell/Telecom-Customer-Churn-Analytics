from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

THRESHOLD = 0.6
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "churn_logreg_pipeline.joblib"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


model = load_model()


def sync_from_slider():
    st.session_state.tenure_num = st.session_state.tenure_slider


def sync_from_number():
    st.session_state.tenure_slider = st.session_state.tenure_num


if "tenure_num" not in st.session_state:
    st.session_state.tenure_num = 12
    st.session_state.tenure_slider = 12

st.title("Müşteri Churn Risk Tahmini")
st.caption("Sentetik veriyle eğitilmiş bir demo modeldir; gerçek karar için kullanılmamalıdır.")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Cinsiyet (gender)", ["Female", "Male"])
    senior = st.selectbox("Yaşlı müşteri (senior citizen)", ["No", "Yes"])
    partner = st.selectbox("Partner", ["No", "Yes"])
    dependents = st.selectbox("Bağımlı (dependents)", ["No", "Yes"])
    st.number_input("Müşteri süresi (ay)", min_value=0, max_value=72, step=1,
                    key="tenure_num", on_change=sync_from_number)
    st.slider("Kaydırarak ayarla", 0, 72, key="tenure_slider", on_change=sync_from_slider)
    tenure = st.session_state.tenure_num
    contract = st.selectbox("Sözleşme", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Kağıtsız fatura", ["Yes", "No"])
    payment = st.selectbox(
        "Ödeme yöntemi",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"],
    )

with col2:
    monthly = st.number_input("Aylık ücret", 0.0, 200.0, 70.0, step=1.0)
    phone = st.selectbox("Telefon hizmeti", ["Yes", "No"])
    if phone == "Yes":
        multiple = st.selectbox("Çoklu hat", ["No", "Yes"])
    else:
        multiple = "No phone service"
    internet = st.selectbox("İnternet hizmeti", ["Fiber optic", "DSL", "No"])

    service_cols = ["online_security", "online_backup", "device_protection",
                    "tech_support", "streaming_tv", "streaming_movies"]
    services = {}
    for name in service_cols:
        if internet == "No":
            services[name] = "No internet service"
        else:
            services[name] = st.selectbox(name.replace("_", " "), ["No", "Yes"])

row = {
    "gender": gender,
    "senior_citizen": senior,
    "partner": partner,
    "dependents": dependents,
    "tenure_months": tenure,
    "phone_service": phone,
    "multiple_lines": multiple,
    "internet_service": internet,
    **services,
    "contract": contract,
    "paperless_billing": paperless,
    "payment_method": payment,
    "monthly_charges": monthly,
    "total_charges": monthly * tenure,
}
X_new = pd.DataFrame([row])

score = model.predict_proba(X_new)[0, 1]

st.subheader("Sonuç")
st.metric("Risk skoru", f"%{score * 100:.1f}")
if score >= THRESHOLD:
    st.error("Riskli müşteri: elde tutma kampanyası için aday.")
else:
    st.success("Düşük risk.")
st.caption(f"Karar eşiği: %{THRESHOLD * 100:.0f}. Skor kalibre edilmiş bir olasılık değildir.")