# 👨‍💼 GenAI-Powered Employee Retention Prediction & HR Decision Support System

### Machine Learning + Large Language Model (LLM) based HR Analytics Capstone
A Machine Learning-based Employee Retention Prediction System developed to identify employees who are likely to seek a job change. The project helps organizations improve retention strategies, workforce planning, and recruitment decisions through predictive analytics.

---

## 📌 Project Overview

Employee attrition is a major challenge for organizations. Understanding which employees are likely to leave enables companies to take proactive actions to improve retention and reduce recruitment costs.

This project uses Machine Learning techniques to predict whether a data scientist is likely to seek a job change based on factors such as:

- Experience
- Education Level
- Company Size
- Company Type
- City Development Index
- Training Hours
- Previous Job Change History
- And more...

---
## ✨ Key Features

- Employee Job Change Prediction
- Multiple Machine Learning Models
- LightGBM + SMOTE Optimization
- Interactive Streamlit Dashboard
- AI-generated HR Recommendations
- Risk Level Classification
- Feature Importance Analysis
- Real-time Prediction

---


## 🎯 Objectives

- Predict employee job change likelihood.
- Identify key factors influencing employee retention.
- Compare multiple Machine Learning algorithms.
- Handle class imbalance using SMOTE.
- Build an interactive Streamlit dashboard for real-time predictions.

---

## 📊 Dataset Information

**Dataset:** HR Analytics - Job Change of Data Scientists

### Dataset Features

| Feature | Description |
|----------|------------|
| city | Employee city |
| city_development_index | Development index of city |
| gender | Employee gender |
| relevent_experience | Relevant work experience |
| enrolled_university | University enrollment status |
| education_level | Highest education level |
| major_discipline | Academic discipline |
| experience | Total years of experience |
| company_size | Current company size |
| company_type | Current company type |
| last_new_job | Years since last job change |
| training_hours | Training hours completed |
| target | Job change indicator |

---

## 🔍 Project Workflow

### 1. Data Understanding
- Dataset inspection
- Missing value analysis
- Target distribution analysis
- Correlation analysis

### 2. Exploratory Data Analysis (EDA)
- Univariate analysis
- Bivariate analysis
- Feature relationship analysis
- Visualization of employee behavior patterns

### 3. Data Preprocessing
- Missing value handling
- Feature transformation
- Label Encoding
- Train-Test Split

### 4. Model Building
- Logistic Regression
- Random Forest

### 5. Advanced Models
- XGBoost
- LightGBM

### 6. Handling Class Imbalance
- SMOTE (Synthetic Minority Oversampling Technique)

### 7. Feature Importance Analysis
- Identification of key drivers behind job change decisions

### 8. Dashboard Development
- Streamlit deployment
- Real-time employee retention prediction

---

## 🤖 GenAI Decision Support Workflow

Employee Details

↓

Machine Learning Prediction (LightGBM)

↓

Risk Probability Calculation

↓

Llama 3.2 (Ollama)

↓

AI Risk Analysis

↓

Personalized HR Recommendations

↓

Decision Support Dashboard


---
 

## 🧠 Generative AI Integration

Unlike traditional prediction systems, this project integrates a locally hosted Large Language Model using Ollama.

After predicting employee attrition probability, Llama 3.2 analyzes the employee profile and generates:

- Personalized Risk Analysis
- Key Factors influencing the prediction
- HR Retention Recommendations
- Natural Language Decision Support

This enables HR professionals to understand not only the prediction but also the reasoning and recommended actions behind it.

---


## 🤖 Machine Learning Models Evaluated

| Model | Accuracy | Recall | ROC-AUC |
|---------|---------|---------|---------|
| Logistic Regression | 77.45% | 29.32% | 0.780 |
| Random Forest | 77.95% | 49.01% | 0.804 |
| XGBoost | 79.54% | 58.22% | 0.815 |
| LightGBM | 79.62% | 61.15% | 0.814 |
| LightGBM + SMOTE | 78.39% | 67.85% | 0.796 |

---

## 🏆 Final Model

### LightGBM + SMOTE

Chosen due to its superior ability to identify employees likely to leave.

### Final Performance

- Accuracy: **78.39%**
- Recall: **67.85%**
- F1 Score: **61.02%**
- ROC-AUC: **79.56%**

---

## 📈 Top Factors Influencing Job Change

Feature importance analysis revealed:

1. Training Hours
2. City Development Index
3. City
4. Experience
5. Company Size
6. Last New Job
7. Company Type
8. Education Level
9. Gender
10. Major Discipline

---

## 🖥️ Dashboard

The project includes an interactive Streamlit dashboard that allows users to:

- Enter employee details
- Predict job change probability
- View employee risk level
- Explore important retention factors

## 🖥️ Dashboard Preview

### Home Page

![Home Page](screenshots/home.png)

### Prediction Page

![Prediction Page](screenshots/prediction.png)

### AI Recommendation

![AI Recommendation](screenshots/genai.png)



---

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning

- Scikit-Learn
- XGBoost
- LightGBM
- Imbalanced-Learn

### Generative AI

- Ollama
- Llama 3.2
- Prompt Engineering

### Deployment

- Streamlit

---

## 📂 Project Structure

```text
employee-retention-prediction/

├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── employee_retention_model.pkl
│   ├── feature_columns.pkl
│   └── label_encoders.pkl
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_preprocessing.ipynb
│   ├── 04_model_building.ipynb
│   ├── 05_advanced_models.ipynb
│   ├── 06_smote_experiments.ipynb
│   ├── 07_feature_importance.ipynb
│   └── 08_dashboard_development.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 Run the Application

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Launch Streamlit App

```bash
streamlit run app.py
```

## 📌 Business Impact

This solution enables organizations to:

- Predict employee attrition before resignation
- Reduce employee turnover costs
- Support HR professionals with AI-generated recommendations
- Improve workforce planning
- Enable data-driven retention strategies
- Transform predictive analytics into actionable HR decision support

---


## 🚀 Future Improvements

- SHAP Explainability
- Docker Deployment
- REST API
- Cloud Deployment
- Multi-language HR Assistant
- HRMS Integration
- Continuous Model Retraining

---


## 👨‍💻 Author

**Siddhant Varma**

Aspiring Data Scientist | AI & ML Enthusiast | Full Stack Developer

---

### Capstone Project

Boston Institute of Analytics (BIA)

Employee Retention Prediction Using Machine Learning
