# 🌱 AgroDoom AI — Smart Crop Recommendation System

**Team Name:** DOOMVERSE (`CR7AC6`)  
**Event:** GDG On Campus NSEC — DOOMSNIGHT ML Sprint 2026  
**Track:** Tier 1 (Earth 616) — Problem Statement 02 *(Beginners Track)*  

### 👥 Team Members
- **Koushik Ghosh** — Team Leader
- **Debanita Roy** — Team Member
- **Mristha Adhikary** — Team Member
- **Akash Das** — Team Member

---

## 🔗 Project Links

- **Live Web App (Streamlit):** *(https://agrodoom-smart-crop-ai-yk3yhw5tzvjehiqxhcyhmd.streamlit.app/)*
- **Demo Video (2-Min Walkthrough):** *(https://drive.google.com/file/d/1lTD6LMn30zmaa2cfNFulMxCXqA_4DZ4j/view?usp=drive_link)*
- **Presentation (PDF):** *(https://drive.google.com/file/d/1I6cRfT1fwUmhOwxwBSDXunCisGZAG7UP/view)*

---

## 📌 Problem Statement

Farmers often struggle to select suitable crops due to unpredictable weather patterns, soil nutrient depletion, pH imbalances, and regional climate shifts. Traditional guesswork leads to reduced crop yields, over-fertilization, and preventable financial losses.

---

## 💡 Proposed Solution

**AgroDoom AI** is a lightweight, browser-based Machine Learning web application that takes **7 soil and climate inputs** and provides:

1. **Top-3 Ranked Crop Recommendations** with probability confidence scores across 22 crops.
2. **Automated Soil Health Tips** detecting acidic/alkaline pH and low N, P, or K levels with practical remedies.
3. **1-Click Regional Soil Presets** (e.g., West Bengal Alluvial, Dry Sandy Soil, High-Rainfall Hill) for fast testing.

---

## 📊 Dataset Information

- **Source:** [Kaggle Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) (by Atharva Ingle)
- **Size:** 2,200 rows × 8 columns (zero missing values)
- **Target Classes:** 22 balanced crops (100 samples each), including Rice, Maize, Jute, Cotton, Coffee, Chickpea, Lentil, Mango, Banana, Apple, Papaya, Coconut, and more.
- **Input Features (7):**
  - `N` — Nitrogen content in soil (kg/ha)
  - `P` — Phosphorus content in soil (kg/ha)
  - `K` — Potassium content in soil (kg/ha)
  - `temperature` — Temperature (°C)
  - `humidity` — Relative humidity (%)
  - `ph` — Soil pH value
  - `rainfall` — Rainfall (mm)

---

## 🤖 AI / ML Approach & Results

We used an **80/20 stratified train-test split** and benchmarked **4 Machine Learning classifiers** on the dataset:

| Model | Test Accuracy |
| :--- | :---: |
| Logistic Regression (with StandardScaler) | 97.27% |
| K-Nearest Neighbors (KNN, k=5) | 97.95% |
| Decision Tree Classifier | 98.64% |
| **Random Forest Classifier (150 trees)** | **99.55%** |

**Random Forest** was selected as the final production model (`crop_model.pkl`) for its highest accuracy, resistance to overfitting, and built-in feature importance explainability.

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Machine Learning & Data:** Pandas, NumPy, Scikit-Learn, Joblib
- **Visualization:** Matplotlib, Seaborn
- **Web App & Deployment:** Streamlit, Streamlit Community Cloud

---

## 📂 Project Structure

```text
SmartCropAI/
├── app.py                      # Interactive Streamlit web application
├── train_and_evaluate.py       # Data loading, 4-model benchmark & chart generation
├── crop_model.pkl              # Trained Random Forest model
├── Crop_recommendation.csv     # Kaggle dataset (2,200 samples)
├── requirements.txt            # Python dependencies
├── model_comparison.png        # Accuracy comparison bar chart
├── confusion_matrix.png        # Random Forest confusion matrix
├── feature_importance.png      # Top predictive features chart
└── README.md # 🌱 AgroDoom AI — Smart Crop Recommendation System

**Team Name:** DOOMVERSE (`CR7AC6`)  
**Event:** GDG On Campus NSEC — DOOMSNIGHT ML Sprint 2026  
**Track:** Tier 1 (Earth 616) — Problem Statement 02 *(Beginners Track)*  

### 👥 Team Members
- **Koushik Ghosh** — Team Leader
- **Debanita Roy** — Team Member
- **Mristha Adhikary** — Team Member
- **Akash Das** — Team Member

---

## 🔗 Project Links

- **Live Web App (Streamlit):** *(Paste your Streamlit Cloud link here)*
- **Demo Video (2-Min Walkthrough):** *(Paste your YouTube Unlisted / Google Drive link here)*
- **GitHub Repository:** `https://github.com/koushikghosh1225-blip/AgroDoom-Smart-Crop-AI`

---

## 📌 Problem Statement

Farmers often struggle to select suitable crops due to unpredictable weather patterns, soil nutrient depletion, pH imbalances, and regional climate shifts. Traditional guesswork leads to reduced crop yields, over-fertilization, and preventable financial losses.

---

## 💡 Proposed Solution

**AgroDoom AI** is a lightweight, browser-based Machine Learning web application that takes **7 soil and climate inputs** and provides:

1. **Top-3 Ranked Crop Recommendations** with probability confidence scores across 22 crops.
2. **Automated Soil Health Tips** detecting acidic/alkaline pH and low N, P, or K levels with practical remedies.
3. **1-Click Regional Soil Presets** (e.g., West Bengal Alluvial, Dry Sandy Soil, High-Rainfall Hill) for fast testing.

---

## 📊 Dataset Information

- **Source:** [Kaggle Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) (by Atharva Ingle)
- **Size:** 2,200 rows × 8 columns (zero missing values)
- **Target Classes:** 22 balanced crops (100 samples each), including Rice, Maize, Jute, Cotton, Coffee, Chickpea, Lentil, Mango, Banana, Apple, Papaya, Coconut, and more.
- **Input Features (7):**
  - `N` — Nitrogen content in soil (kg/ha)
  - `P` — Phosphorus content in soil (kg/ha)
  - `K` — Potassium content in soil (kg/ha)
  - `temperature` — Temperature (°C)
  - `humidity` — Relative humidity (%)
  - `ph` — Soil pH value
  - `rainfall` — Rainfall (mm)

---

## 🤖 AI / ML Approach & Results

We used an **80/20 stratified train-test split** and benchmarked **4 Machine Learning classifiers** on the dataset:

| Model | Test Accuracy |
| :--- | :---: |
| Logistic Regression (with StandardScaler) | 97.27% |
| K-Nearest Neighbors (KNN, k=5) | 97.95% |
| Decision Tree Classifier | 98.64% |
| **Random Forest Classifier (150 trees)** | **99.55%** |

**Random Forest** was selected as the final production model (`crop_model.pkl`) for its highest accuracy, resistance to overfitting, and built-in feature importance explainability.

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Machine Learning & Data:** Pandas, NumPy, Scikit-Learn, Joblib
- **Visualization:** Matplotlib, Seaborn
- **Web App & Deployment:** Streamlit, Streamlit Community Cloud

---

## 📂 Project Structure

```text
SmartCropAI/
├── app.py                      # Interactive Streamlit web application
├── train_and_evaluate.py       # Data loading, 4-model benchmark & chart generation
├── crop_model.pkl              # Trained Random Forest model
├── Crop_recommendation.csv     # Kaggle dataset (2,200 samples)
├── requirements.txt            # Python dependencies
├── model_comparison.png        # Accuracy comparison bar chart
├── confusion_matrix.png        # Random Forest confusion matrix
├── feature_importance.png      # Top predictive features chart
└── README.md                   # Project documentation
```

---

## 🚀 How to Run Locally

1. **Clone this repository:**
   ```bash
   git clone [https://github.com/koushikghosh1225-blip/AgroDoom-Smart-Crop-AI.git](https://github.com/koushikghosh1225-blip/AgroDoom-Smart-Crop-AI.git)
   cd AgroDoom-Smart-Crop-AI
   ```

2. **Install the required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the model and generate evaluation charts:**
   ```bash
   python train_and_evaluate.py
   ```

4. **Launch the Streamlit web app:**
   ```bash
   streamlit run app.py
   ```

---

## 🔮 Future Scope

- **Live Weather API Integration:** Auto-fetch real-time temperature, humidity, and rainfall using GPS location.
- **Regional Language Support:** Add Bengali and Hindi interfaces for wider accessibility among farmers.
- **Market Price Integration:** Rank recommended crops by expected profit using live mandi prices.
- **IoT & Disease Detection:** Connect ESP32 soil NPK sensors and add a CNN-based leaf disease scanner.

---

## 🙏 Acknowledgements

- **GDG On Campus — Netaji Subhash Engineering College (NSEC)** for organizing DOOMSNIGHT ML Sprint 2026.
- **Kaggle Open Data Community** for the Crop Recommendation Dataset.                  # Project documentation
