# House Price Prediction using Multiple Linear Regression

A Flask web application that predicts a house price from user-provided property details using a trained Multiple Linear Regression model.

## Project overview

This project connects a saved regression model to a browser-based form. It demonstrates how a machine learning model can be loaded by a Python backend and used to return predictions through a web interface.

## Technology stack

- **Python** – application logic
- **Pandas / NumPy** – data and numerical processing during model development
- **Scikit-learn** – Multiple Linear Regression
- **Flask** – web application and form handling
- **HTML / CSS** – frontend
- **Pickle** – saved model loading
- **Render** – deployment

## Workflow

```text
Property data
    ↓
Data preparation
    ↓
Train / test split
    ↓
Multiple Linear Regression
    ↓
Model evaluation
    ↓
Save trained model
    ↓
Flask application
    ↓
User submits property details
    ↓
Predicted house price
```

## Run locally

```bash
git clone https://github.com/reddy575-alt/miniproject1.git
cd miniproject1
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies and run the app:

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Live demo

[Open House Price Prediction](https://miniproject1-tpd8.onrender.com/)

## Repository structure

```text
miniproject1/
├── app.py
├── mlr.pkl
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

The serialized model is included in the repository. The original training dataset and experimentation notebook/scripts are not listed in the current repository root.

## Model notes

Multiple Linear Regression estimates a target value from multiple input features:

```text
y = b0 + b1*x1 + b2*x2 + ... + bn*xn
```

Model quality should be assessed on held-out data using suitable regression metrics. No accuracy claim is made here because regression performance should be reported with the actual evaluation metric and test results.

## Author

**Macha G. R. P. Himavantha Reddy**  
Computer Science | Python | Machine Learning
