# 📊 Customer Segmentation & Interactive Classifier / Kundensegmentierung & Interaktiver Klassifikator

[Live app](https://bb-customer-segmentation.streamlit.app/)

[🇬🇧 English Version](#-english-version) | [🇩🇪 Deutsche Version](#-deutsche-version)

---

## 🇬🇧 English Version

An end-to-end data science and machine learning project designed to help marketing teams understand customer behavior, identify distinct target groups, and tailor campaigns effectively.

Developed in close alignment with marketing workflows, this project combines exploratory data analysis, unsupervised machine learning (**K-Means Clustering**), and an interactive **Streamlit** web application for real-time customer categorization.

### 🎯 Business Context & Goal

Generic marketing campaigns often result in lower engagement and wasted budget. By grouping customers based on demographic and behavioral attributes, marketing teams can:

* Identify high-value and at-risk customer segments.
* Design personalized messaging, promotions, and product recommendations.
* Quickly classify new or existing customers without needing to write code.

### ✨ Key Features

* **Data Preprocessing & EDA:** Cleaned raw customer datasets, handled missing values/outliers, and scaled features for distance-based clustering.
* **Visual Insights:** Generated clear distribution plots, correlation heatmaps, and cluster profiles using **Seaborn** and **Matplotlib**.
* **K-Means Clustering:** Determined the optimal number of clusters (using the Elbow Method / Silhouette Score) and trained a **Scikit-Learn** K-Means model to segment customers into actionable personas.
* **Interactive Streamlit App:** A user-friendly web interface allowing marketing stakeholders to input customer attributes and immediately see which segment they belong to, along with tailored campaign recommendations.

### 🛠️ Tech Stack

* **Language:** Python 3.9+
* **Data Manipulation:** Pandas, NumPy
* **Machine Learning:** Scikit-Learn
* **Data Visualization:** Seaborn, Matplotlib
* **Web App / Deployment:** Streamlit

### 📂 Project Structure

```text
├── data/                   # Raw and processed datasets
├── notebooks/              # Jupyter notebooks for EDA, feature engineering, and clustering
├── models/                 # Saved K-Means model and scaler artifacts (.pkl / .joblib)
├── app.py                  # Main Streamlit web application
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

### 🚀 Getting Started

#### 1. Clone the repository

```bash
git clone https://github.com/your-username/customer-segmentation.git
cd customer-segmentation
```

#### 2. Create a virtual environment & install dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Run the Streamlit app

```bash
streamlit run app.py
```

The app will open automatically in your default browser at `http://localhost:8501`.

### 📈 Example Cluster Personas

Depending on the dataset features (e.g., Age, Annual Income, Spending Score), the model segments customers into intuitive groups such as:

1. **High-Value Loyalists:** High income, high spending — ideal for VIP loyalty programs.
2. **Careful Savers:** High income, low spending — responsive to quality-driven value propositions.
3. **Impulse / Trend Buyers:** Moderate-to-low income, high spending — responsive to seasonal discounts and flash sales.
4. **Budget-Conscious:** Lower income, lower spending — responsive to essential bundles and price promotions.

### 🤝 Collaboration & Future Improvements

* Add batch CSV upload inside the Streamlit app so marketing teams can segment entire mailing lists at once.
* Integrate automated cluster summary exports (PDF/CSV) for campaign planning meetings.

[⬆️ Back to Top](#-customer-segmentation--interactive-classifier--kundensegmentierung--interaktiver-klassifikator)

---

## 🇩🇪 Deutsche Version

Ein End-to-End-Data-Science- und Machine-Learning-Projekt, das Marketingteams dabei unterstützt, Kundenverhalten zu verstehen, klar abgegrenzte Zielgruppen zu identifizieren und Kampagnen gezielt zuzuschneiden.

Entwickelt in enger Abstimmung mit den Arbeitsabläufen im Marketing, verbindet dieses Projekt explorative Datenanalyse, unüberwachtes maschinelles Lernen (**K-Means-Clustering**) und eine interaktive **Streamlit**-Webanwendung zur Echtzeit-Kategorisierung von Kunden.

### 🎯 Geschäftskontext & Zielsetzung

Allgemein gehaltene Marketingkampagnen führen oft zu geringerer Interaktion und unnötigen Streuverlusten. Durch die Gruppierung von Kunden anhand demografischer und verhaltensbezogener Merkmale können Marketingteams:

* Wertvolle sowie abwanderungsgefährdete Kundensegmente identifizieren.
* Personalisierte Botschaften, Aktionen und Produktempfehlungen gestalten.
* Neue oder bestehende Kunden schnell und ohne Programmierkenntnisse einordnen.

### ✨ Hauptfunktionen

* **Datenvorverarbeitung & EDA:** Bereinigung von Rohdaten, Behandlung fehlender Werte und Ausreißer sowie Skalierung der Merkmale für distanzbasiertes Clustering.
* **Visuelle Erkenntnisse:** Erstellung übersichtlicher Verteilungsdiagramme, Korrelations-Heatmaps und Cluster-Profile mit **Seaborn** und **Matplotlib**.
* **K-Means-Clustering:** Bestimmung der optimalen Cluster-Anzahl (mithilfe der Elbow-Methode / des Silhouette-Scores) und Training eines **Scikit-Learn**-K-Means-Modells zur Einteilung der Kunden in praxisnahe Personas.
* **Interaktive Streamlit-App:** Eine benutzerfreundliche Weboberfläche, über die Marketing-Stakeholder Kundenmerkmale eingeben und sofort das zugehörige Segment samt passenden Kampagnenempfehlungen einsehen können.

### 🛠️ Tech-Stack

* **Programmiersprache:** Python 3.9+
* **Datenverarbeitung:** Pandas, NumPy
* **Machine Learning:** Scikit-Learn
* **Datenvisualisierung:** Seaborn, Matplotlib
* **Web-App / Deployment:** Streamlit

### 📂 Projektstruktur

```text
├── data/                   # Rohdaten und aufbereitete Datensätze
├── notebooks/              # Jupyter Notebooks für EDA, Feature Engineering und Clustering
├── models/                 # Gespeichertes K-Means-Modell und Scaler-Artefakte (.pkl / .joblib)
├── app.py                  # Hauptanwendung der Streamlit-Web-App
├── requirements.txt        # Python-Abhängigkeiten
└── README.md               # Projektdokumentation
```

### 🚀 Erste Schritte

#### 1. Repository klonen

```bash
git clone https://github.com/your-username/customer-segmentation.git
cd customer-segmentation
```

#### 2. Virtuelle Umgebung erstellen & Abhängigkeiten installieren

```bash
python -m venv venv
source venv/bin/activate  # Unter Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Streamlit-App starten

```bash
streamlit run app.py
```

Die App öffnet sich automatisch in Ihrem Standardbrowser unter `http://localhost:8501`.

### 📈 Beispielhafte Cluster-Personas

Abhängig von den Merkmalen im Datensatz (z. B. Alter, Jahreseinkommen, Ausgabenscore) unterteilt das Modell Kunden in intuitive Gruppen wie:

1. **Umsatzstarke Stammkunden (High-Value Loyalists):** Hohes Einkommen, hohe Ausgaben – ideal für VIP-Treueprogramme.
2. **Bedachte Sparer (Careful Savers):** Hohes Einkommen, geringe Ausgaben – empfänglich für qualitätsorientierte Nutzenversprechen.
3. **Impuls- / Trendkäufer (Impulse / Trend Buyers):** Mittleres bis geringes Einkommen, hohe Ausgaben – empfänglich für saisonale Rabatte und Kurzzeitaktionen.
4. **Preisbewusste Kunden (Budget-Conscious):** Geringeres Einkommen, geringe Ausgaben – empfänglich für Basispakete und Preisaktionen.

### 🤝 Zusammenarbeit & Geplante Erweiterungen

* Integration eines Batch-CSV-Uploads in der Streamlit-App, damit Marketingteams ganze Verteilerlisten auf einmal segmentieren können.
* Automatischer Export von Cluster-Zusammenfassungen (PDF/CSV) für Kampagnen-Planungsmeetings.

[⬆️ Nach oben](#-customer-segmentation--interactive-classifier--kundensegmentierung--interaktiver-klassifikator)
