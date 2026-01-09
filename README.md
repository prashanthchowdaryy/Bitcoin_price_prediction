BITCOIN PRICE PREDICTION USING MACHINE LEARNING

This project is a Machine Learning–based application that predicts the Bitcoin (BTC) closing price using selected cryptocurrency market indicators.
It demonstrates an end-to-end ML workflow, from data preprocessing and model training to deployment using a Streamlit web interface.

PROJECT OVERVIEW

The application uses a Random Forest Regression model to estimate the Bitcoin closing price based on market-related numerical features such as USDT and BNB prices and volumes.

The trained model and preprocessing scaler are saved and reused during inference, allowing predictions without retraining and ensuring consistent results.

MACHINE LEARNING APPROACH

Problem Type: Regression
Algorithm Used: Random Forest Regressor
Feature Scaling: MinMaxScaler
Evaluation Metrics:

Mean Squared Error (MSE)

R-squared (R²)

Model persistence is handled using Pickle to store and reload trained artifacts.

INPUT FEATURES

The model predicts the Bitcoin closing price using the following inputs:

USDT Close Price

USDT Volume

BNB Close Price

BNB Volume

All input values are scaled using the same scaler applied during training to avoid data leakage and maintain prediction accuracy.

WEB APPLICATION

The frontend is developed using Streamlit and provides:

A clean, professional user interface

Sidebar-based numeric input fields

One-click prediction of BTC close price

Real-time inference using a saved ML model

The application can be run locally or deployed on Streamlit Cloud.

PROJECT STRUCTURE

bitcoin_prediction/

app.py
Streamlit application for frontend and inference

random_forest_model.pkl
Trained Random Forest regression model

scaler.pkl
Saved MinMaxScaler used during preprocessing

Bitcoin_prediction.ipynb
Notebook containing data generation, training, and evaluation

requirements.txt
List of project dependencies

README.txt
Project documentation

HOW TO RUN THE PROJECT

Step 1: Clone the repository
git clone https://github.com/your-username/bitcoin-price-prediction.git

cd bitcoin-price-prediction

Step 2: Install dependencies
pip install -r requirements.txt

Step 3: Run the Streamlit app
streamlit run app.py

The application will open in the browser at:
http://localhost:8501

OUTPUT

The application displays the predicted Bitcoin closing price based on user-provided inputs with instant feedback.

TECHNOLOGIES USED

Python
Scikit-learn
Pandas
NumPy
Streamlit

LEARNING OUTCOMES

This project demonstrates:

End-to-end machine learning pipeline design

Feature scaling and preprocessing best practices

Model serialization and reuse

Deployment of ML models using Streamlit

Practical ML application development

FUTURE ENHANCEMENTS

Integration with real-time cryptocurrency data APIs

Addition of confidence intervals for predictions

Extension to time-series forecasting models

Public deployment on Streamlit Cloud

Enhanced visual analytics

FINAL NOTE

This project focuses on building a practical, deployable machine learning application rather than isolated experimentation.

Built with fundamentals.
Designed for real-world use.
