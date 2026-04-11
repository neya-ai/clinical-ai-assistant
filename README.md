# Clinical AI Assistant

**Hybrid AI System for Clinical Note Analysis using Machine Learning & Rule-Based NLP**

---

## :rocket: Project Overview

This project is an **AI-powered clinical note analysis tool** that demonstrates how machine learning can be applied to unstructured text data in a healthcare-inspired classification task to:

   - Extract key symptoms using rule-based NLP  
   - Predict patient risk level using a machine learning model  

It demonstrates a **full end-to-end AI pipeline**, combining traditional logic with modern machine learning techniques in an interactive web application.

Built using **Python**, **Streamlit**, and **scikit-learn**, the app is lightweight, interpretable, and easy to deploy.

---

## :brain: Key Features

- :mag: Symptom Extraction (Rule-Based NLP)  
Detects key symptoms such as fever, cough, fatigue, and shortness of breath from clinical notes  

- :robot: Machine Learning Risk Prediction  
Uses a trained Logistic Regression model to classify patient risk as High or Low  

- :bar_chart: Confidence Score Output  
Displays prediction confidence to provide transparency into model decisions  

- :desktop_computer: Interactive Streamlit UI  
Clean and interactive interface for real-time inference

- :gear: End-to-End ML Pipeline  
Includes data processing, training, evaluation, and deployment  

---

## :hammer_and_wrench: Tech Stack

- Python  
- pandas  
- scikit-learn  
- Streamlit  
- CountVectorizer (NLP)  
- Logistic Regression  

---

## :zap: How It Works

### 1. Rule-Based Processing
- Clinical note is analysed using keyword matching
- Symptoms are extracted from free-text input

### 2. Machine Learning Pipeline
- Text is converted into numerical features using **CountVectorizer**
- A **Logistic Regression** model predicts risk level
- **Model outputs:**
   - Risk classification (High / Low)
   - Confidence score (%)

### 3. Output
- Symptoms are displayed (rule-based)
- Risk level + confidence shown (ML-based)

---

## :bar_chart: Model Performance

- **Model**: Logistic Regression
- **Accuracy**: ~83%
> :warning: **Note:**  
> The dataset used is small and synthetic. Results are intended to demonstrate the ML pipeline rather than provide clinical-grade predictions.

---
## :file_folder: Project Structure

```bash
clinical-ai-assistant/
│
├── app.py            # Streamlit application
├── model.py          # ML model pipeline
├── data.csv          # Training dataset
├── requirements.txt  # Dependencies
├── README.md
└── screenshots/
```
---

## :dart: Why This Project Matters

- Demonstrates **real-world application of AI in healthcare**  
- Shows ability to build a **hybrid AI system (rule-based + ML)**  
- Covers the **full ML lifecycle:**  
    - Data handling  
    - Feature engineering  
    - Model training  
    - Evaluation  
    - Deployment  
- Designed with interpretability and usability in mind  

---
## :warning: Limitations  

- Uses a **small synthetic dataset**  
- Not trained on real clinical data  
- Predictions are **not suitable for medical decision-making**  

---
## :framed_picture: Demo

<p align="center">
  <img src="screenshots/home.png" width="500"/><br/>
  <strong>Home screen of the Clinical AI Assistant</strong><br/><br/>

<p align="center">
  <img src="screenshots/input.png" width="500"/><br/>
  <strong>User input interface</strong><br/><br/>

<p align="center">
  <img src="screenshots/output.png" width="500"/><br/>
  <strong>Generated AI output</strong>
</p>

---

## :computer: How to Run Locally

1. Clone this repository:

```bash
git clone https://github.com/neya-ai/clinical-ai-assistant.git
cd clinical-ai-assistant
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Run the app:
```bash
streamlit run app.py
```
---

## :bulb: Key Learning

- Building a supervised machine learning model for text classification  
- Converting text data into numerical features using CountVectorizer  
- Training and evaluating classification models using scikit-learn  
- Designing and deploying a simple ML-powered web application  

---

## :crystal_ball: Future Improvements

- Use real-world clinical datasets  
- Implement advanced NLP techniques (e.g. TF-IDF, embeddings)  
- Integrate Large Language Models (LLMs)  
- Deploy as a cloud-based application  

---

## :warning: Disclaimer

This tool is for educational and demonstration purposes only and should not be used for real clinical decision-making.

---