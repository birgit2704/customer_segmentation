import streamlit as st
import pandas as pd
import numpy as np
import joblib

# 1. Page Configuration
st.set_page_config(
    page_title="Customer Segmentation AI",
    page_icon="🎯",
    layout="centered"
)

# 2. Initialize Language State
if "lang" not in st.session_state:
    st.session_state.lang = "en"


def toggle_language():
    st.session_state.lang = "de" if st.session_state.lang == "en" else "en"


# 3. Translations Dictionary
TEXTS = {
    "en": {
        "title": "🎯 Customer Segmentation",
        "subtitle": "Enter behavioral and demographic metrics below to classify a customer profile.",
        "toggle_btn": "🇩🇪 Deutsch",
        "sec_demo": "Demographics & Spend",
        "age": "Age",
        "income": "Annual Income ($)",
        "spending": "Total Spending ($)",
        "sec_engage": "Engagement & Purchase Channels",
        "web_purchases": "Web Purchases",
        "web_visits": "Web Visits / Month",
        "store_purchases": "Store Purchases",
        "recency": "Recency (Days Since Last Purchase)",
        "predict_btn": "Predict Customer Segment",
        "result_header": "Predicted Segment",
        "all_segments": "ALL SEGMENTS:",
        "clusters": {
            0: {"name": "LOYAL", "desc": "Consistent, high-retention customers who engage regularly across channels."},
            1: {"name": "LOW END", "desc": "Budget-conscious shoppers with lower average order values."},
            2: {"name": "GOOD", "desc": "Solid, reliable buyers with healthy spending and engagement metrics."},
            3: {"name": "MEDIUM", "desc": "Average-tier customers with moderate purchase frequency and growth potential."},
            4: {"name": "POOR", "desc": "At-risk or low-activity customers who haven't purchased recently."},
            5: {"name": "PREMIUM", "desc": "High-income, top-spending VIP customers driving maximum revenue."}
        }
    },
    "de": {
        "title": "🎯 Kundensegmentierung",
        "subtitle": "Geben Sie unten Verhaltens- und Demografiedaten ein, um ein Kundenprofil zu klassifizieren.",
        "toggle_btn": "🇬🇧 English",
        "sec_demo": "Demografie & Ausgaben",
        "age": "Alter",
        "income": "Jahreseinkommen ($)",
        "spending": "Gesamtausgaben ($)",
        "sec_engage": "Interaktion & Kaufkanäle",
        "web_purchases": "Online-Käufe",
        "web_visits": "Website-Besuche / Monat",
        "store_purchases": "Filialkäufe",
        "recency": "Aktualität (Tage seit letztem Kauf)",
        "predict_btn": "Kundensegment vorhersagen",
        "result_header": "Vorhergesagtes Segment",
        "all_segments": "ALLE SEGMENTE:",
        "clusters": {
            0: {"name": "LOYAL", "desc": "Treue Stammkunden mit hoher Kundenbindung, die regelmäßig über alle Kanäle einkaufen."},
            1: {"name": "NIEDRIGPREIS", "desc": "Preisbewusste Käufer mit geringerem durchschnittlichem Bestellwert."},
            2: {"name": "GUT", "desc": "Solide, zuverlässige Käufer mit gesunden Ausgaben- und Interaktionswerten."},
            3: {"name": "MITTEL", "desc": "Durchschnittskunden mit moderater Kaufhäufigkeit und Wachstumspotenzial."},
            4: {"name": "SCHWACH", "desc": "Abwanderungsgefährdete oder wenig aktive Kunden ohne kürzliche Käufe."},
            5: {"name": "PREMIUM", "desc": "Einkommensstarke VIP-Kunden mit höchsten Ausgaben und maximalem Umsatzbeitrag."}
        }
    }
}

t = TEXTS[st.session_state.lang]

# Cluster Accent Colors
CLUSTER_COLORS = {
    0: "#10b981",
    1: "#64748b",
    2: "#3b82f6",
    3: "#f59e0b",
    4: "#ef4444",
    5: "#8b5cf6"
}

# 4. Adaptive CSS (Light & Dark Mode compatible)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-image: radial-gradient(circle at 15% 15%, rgba(99, 102, 241, 0.14) 0%, transparent 45%),
                          radial-gradient(circle at 85% 85%, rgba(16, 185, 129, 0.10) 0%, transparent 45%);
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    h1 {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em;
        margin-bottom: 0.2rem !important;
    }

    .subtitle {
        color: var(--text-color);
        opacity: 0.72;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }

    /* Frosted Container Card */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22) !important;
        border-radius: 16px !important;
        padding: 0.75rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.06);
    }

    .section-label {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #6366f1;
        font-weight: 700;
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }

    div[data-testid="stNumberInput"] div[data-baseweb="input"] {
        border-radius: 10px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.25) !important;
    }

    /* Primary Button (Predict) */
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button:first-child {
        background: linear-gradient(90deg, #4f46e5 0%, #6366f1 100%);
        color: #ffffff !important;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.5rem;
        width: 100%;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.35);
        transition: all 0.2s ease-in-out;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.5);
    }

    /* Secondary Language Toggle Button (Top Right) */
    div[data-testid="stHorizontalBlock"]:first-of-type div.stButton > button {
        border-radius: 999px;
        font-weight: 600;
        font-size: 0.85rem;
        padding: 0.35rem 0.9rem;
        border: 1px solid rgba(128, 128, 128, 0.3);
        background-color: var(--secondary-background-color);
        color: var(--text-color);
        margin-top: 0.6rem;
    }

    div[data-testid="stHorizontalBlock"]:first-of-type div.stButton > button:hover {
        border-color: #6366f1;
        color: #6366f1;
    }

    /* Result Card */
    .result-card {
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1.5rem;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.08);
        border-left-width: 6px;
        border-left-style: solid;
    }

    .badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 0.75rem;
    }
    .badge {
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        background-color: var(--background-color);
        border: 1px solid rgba(128, 128, 128, 0.28);
        color: var(--text-color);
        opacity: 0.75;
    }
    .badge-active {
        opacity: 1;
        color: #ffffff !important;
        border-color: transparent;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# 5. Load Models with Caching


@st.cache_resource
def load_models():
    kmeans = joblib.load('model/kmeans_model.pkl')
    scaler = joblib.load('model/scaler.pkl')
    return kmeans, scaler


kmeans, scaler = load_models()

# 6. Top Header Row with Language Toggle Button
title_col, lang_col = st.columns([4, 1])
with title_col:
    st.title(t["title"])
with lang_col:
    st.button(t["toggle_btn"], on_click=toggle_language,
              use_container_width=True)

st.markdown(f'<p class="subtitle">{t["subtitle"]}</p>', unsafe_allow_html=True)

# 7. Main Input Card Container
with st.container(border=True):
    st.markdown(
        f'<div class="section-label">{t["sec_demo"]}</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.number_input(t["age"], min_value=18, max_value=100, value=35)
    with col2:
        income = st.number_input(
            t["income"], min_value=0, max_value=200000, value=50000, step=1000)
    with col3:
        total_spending = st.number_input(
            t["spending"], min_value=0, max_value=5000, value=1000, step=50)

    st.markdown(
        f'<div class="section-label">{t["sec_engage"]}</div>', unsafe_allow_html=True)
    col4, col5 = st.columns(2)
    with col4:
        num_web_purchases = st.number_input(
            t["web_purchases"], min_value=0, max_value=100, value=10)
        num_web_visits = st.number_input(
            t["web_visits"], min_value=0, max_value=50, value=5)
    with col5:
        num_store_visits = st.number_input(
            t["store_purchases"], min_value=0, max_value=100, value=10)
        recency = st.number_input(
            t["recency"], min_value=0, max_value=365, value=30)

    st.markdown("<br>", unsafe_allow_html=True)
    predict_clicked = st.button(t["predict_btn"])

# 8. Prediction & Visual Output
if predict_clicked:
    # Keep DataFrame column names identical to what scaler/kmeans were trained on
    input_data = pd.DataFrame({
        'Age': [age],
        'Income': [income],
        'Total_Spending': [total_spending],
        'NumWebPurchases': [num_web_purchases],
        'NumStorePurchases': [num_store_visits],
        'NumWebVisitsMonth': [num_web_visits],
        'Recency': [recency]
    })

    input_scaled = scaler.transform(input_data)
    cluster = int(kmeans.predict(input_scaled)[0])

    color = CLUSTER_COLORS.get(cluster, "#6366f1")
    cluster_meta = t["clusters"].get(cluster, {"name": "UNKNOWN", "desc": ""})

    badges_html = ""
    for cid, cdata in t["clusters"].items():
        active_class = "badge badge-active" if cid == cluster else "badge"
        style = f"background-color: {color};" if cid == cluster else ""
        badges_html += f'<span class="{active_class}" style="{style}">Cluster {cid}: {cdata["name"]}</span>'

    st.markdown(f"""
    <div class="result-card" style="border-left-color: {color};">
        <div style="font-size: 0.8rem; font-weight: 600; color: var(--text-color); opacity: 0.65; text-transform: uppercase; letter-spacing: 0.06em;">
            {t["result_header"]}
        </div>
        <div style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 1.8rem; font-weight: 800; color: {color}; margin: 4px 0;">
            Cluster {cluster} — {cluster_meta["name"]}
        </div>
        <p style="color: var(--text-color); opacity: 0.88; margin-bottom: 14px; font-size: 0.95rem;">
            {cluster_meta["desc"]}
        </p>
        <div style="border-top: 1px solid rgba(128, 128, 128, 0.22); padding-top: 10px;">
            <span style="font-size: 0.75rem; color: var(--text-color); opacity: 0.6; font-weight: 700; letter-spacing: 0.05em;">{t["all_segments"]}</span>
            <div class="badge-container">
                {badges_html}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
