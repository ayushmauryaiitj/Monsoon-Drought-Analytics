# 🌦 Monsoon & Drought Analytics

### Machine Learning Based Drought Risk Assessment using Indian Climate Data

An end-to-end Climate Analytics and Drought Risk Prediction system built using historical Indian rainfall data and Machine Learning.

The project analyzes long-term rainfall patterns across India, performs state-wise climate analytics, and predicts drought risk using a Random Forest classifier through an interactive Streamlit dashboard.

---

## 🚀 Live Demo

🌐 Streamlit App:

https://monsoon-drought-analytics.streamlit.app/

---

## 📌 Project Overview

Climate variability and drought events have significant impacts on agriculture, water resources, and environmental sustainability.

This project leverages more than a century of Indian rainfall observations to:

- Analyze long-term rainfall trends
- Explore state-wise climate patterns
- Assess drought risk using Machine Learning
- Visualize climate insights through an interactive dashboard

---

## 📊 Dataset Information

### Dataset

**Rainfall in India (1901–2015)**

### Statistics

| Metric | Value |
|----------|----------|
| Records | 4116 |
| Time Span | 1901–2015 |
| Coverage | Indian Subdivisions |
| Features | Monthly Rainfall Data |

### Input Features

| Feature | Description |
|----------|----------|
| JAN | January Rainfall |
| FEB | February Rainfall |
| MAR | March Rainfall |
| APR | April Rainfall |
| MAY | May Rainfall |
| JUN | June Rainfall |
| JUL | July Rainfall |
| AUG | August Rainfall |
| SEP | September Rainfall |
| OCT | October Rainfall |
| NOV | November Rainfall |
| DEC | December Rainfall |

---

## 🛠 Technology Stack

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Scikit-Learn
- Streamlit
- Joblib

### Machine Learning

- Random Forest Classifier
- Feature Importance Analysis
- Climate Data Analytics

---

## 🔬 Methodology

### Data Preprocessing

- Missing Value Handling
- Feature Selection
- Data Cleaning
- Drought Label Generation

### Exploratory Data Analysis

- India Rainfall Trend Analysis
- Climate Pattern Exploration
- Feature Distribution Analysis

### Machine Learning Pipeline

1. Data Preparation
2. Feature Engineering
3. Train-Test Split
4. Random Forest Training
5. Performance Evaluation
6. Deployment using Streamlit

---

## 📈 Dashboard Features

### 📈 Rainfall Trend Analysis

Visualizes long-term rainfall trends across India.

### 📍 State-wise Climate Analytics

Explore rainfall behavior for different Indian subdivisions.

### 🌵 Drought Risk Prediction

Predict drought risk using monthly rainfall inputs.

### 📊 Feature Importance

Identify which months contribute most to drought prediction.

### 📉 Drought Probability

Probability-based drought assessment for improved interpretability.

---

## 🧠 Machine Learning Model

### Random Forest Classifier

The model learns rainfall patterns associated with drought-prone conditions and predicts drought risk from monthly rainfall observations.

### Model Performance

| Metric | Value |
|----------|----------|
| Accuracy | 96.45% |
| Algorithm | Random Forest |
| Dataset Size | 4116 Records |

---

## 📂 Project Structure

```text
Monsoon-Drought-Analytics
│
├── data
│   ├── rainfall in india 1901-2015.csv
│   └── district wise rainfall normal.csv
│
├── models
│   └── drought_rf.pkl
│
├── outputs
│   ├── rainfall_trend.png
│   └── feature_importance.png
│
├── app.py
├── train.py
├── eda.py
├── predict.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/ayushmauryaiitj/Monsoon-Drought-Analytics.git
```

Move into project directory:

```bash
cd Monsoon-Drought-Analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

### Train Model

```bash
python train.py
```

### Generate Visualizations

```bash
python eda.py
```

### Launch Dashboard

```bash
streamlit run app.py
```

---

## 🌍 Applications

- Climate Analytics
- Drought Risk Assessment
- Agricultural Planning
- Water Resource Management
- Environmental Monitoring
- Climate Informatics

---

## 🔮 Future Improvements

- XGBoost Implementation
- LSTM-Based Forecasting
- Real-Time Weather API Integration
- Geospatial Rainfall Mapping
- Drought Severity Classification
- Climate Risk Monitoring System

---

## 👨‍💻 Author

**Ayush Maurya**

B.S. Applied AI & Data Science

Indian Institute of Technology Jodhpur

---

## ⭐ Key Highlights

✅ Climate Analytics

✅ Machine Learning

✅ Drought Risk Prediction

✅ Random Forest Classification

✅ Interactive Streamlit Dashboard

✅ State-wise Rainfall Analysis

✅ Environmental Data Science

---

If you found this project useful, consider giving it a ⭐ on GitHub.