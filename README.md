# 🏠 House Price Prediction using Multiple Linear Regression

## 📌 Project Overview

This project is a **House Price Prediction** system built using **Multiple Linear Regression (MLR)**. The model uses multiple features of a house to predict its price.

The project demonstrates the complete machine learning workflow, from data manipulation and model training to evaluation and deployment as a web application.

### Key Features

* Data manipulation using **Pandas**
* Data preprocessing
* Feature selection
* Train-test splitting
* Multiple Linear Regression model training
* House price prediction
* Manual calculation of model evaluation metrics
* Model serialization using Pickle
* Flask-based web application
* Deployment using Render

---

## 🛠️ Technologies Used

| Technology       | Purpose                              |
| ---------------- | ------------------------------------ |
| **Python**       | Programming language                 |
| **Pandas**       | Data manipulation and preprocessing  |
| **NumPy**        | Numerical calculations               |
| **Scikit-learn** | Machine learning model training      |
| **Flask**        | Web application and backend          |
| **HTML/CSS**     | Frontend                             |
| **Pickle**       | Saving and loading the trained model |
| **Render**       | Application deployment               |

---

## 🤖 Machine Learning Model

The project uses **Multiple Linear Regression**.

Multiple Linear Regression predicts a dependent variable using multiple independent variables.

### Mathematical Representation

```text
Y = b₀ + b₁X₁ + b₂X₂ + ... + bₙXₙ
```

Where:

* `Y` = Predicted house price
* `b₀` = Intercept
* `b₁ ... bₙ` = Regression coefficients
* `X₁ ... Xₙ` = Input features

The model learns the relationship between the house features and their corresponding prices during training.

---

## 📊 Dataset

The dataset contains information about houses and their corresponding prices.

The input features are used as **independent variables**, while the house price is the **dependent/target variable**.

### Data Processing

**Pandas** was used for:

* Loading the dataset
* Inspecting the dataset
* Selecting required columns
* Data preprocessing
* Separating independent and dependent variables
* Preparing the dataset for model training

---

## 🔄 Machine Learning Workflow

```text
                 Dataset
                    ↓
          Data Manipulation
              using Pandas
                    ↓
            Data Preprocessing
                    ↓
             Feature Selection
                    ↓
             Train-Test Split
                    ↓
        Multiple Linear Regression
                    ↓
             Model Training
                    ↓
                Prediction
                    ↓
       Manual Evaluation Calculation
                    ↓
             Model Serialization
                    ↓
           Flask Web Application
                    ↓
               Deployment
```

---

## 📈 Model Evaluation

The model evaluation calculations were implemented **manually** rather than relying completely on built-in evaluation functions.

The predicted values were compared with the actual values to calculate the model's error/performance.

### Prediction Process

```text
Actual House Price
        ↓
Compare
        ↑
Predicted House Price
        ↓
Calculate Error
```

Implementing the calculations manually helped in understanding the mathematical process behind model evaluation.

---

## 🌐 Web Application

A **Flask web application** was developed to provide a simple interface for users to enter house-related features and receive a predicted house price.

### Application Flow

```text
User enters house details
          ↓
       HTML Form
          ↓
        Flask
          ↓
   Trained MLR Model
          ↓
    Price Prediction
          ↓
 Display Predicted Price
```

---

## 🚀 Live Deployment

The application is deployed using **Render**.

### 🔗 Live Demo

**[House Price Prediction – Live Application](https://miniproject1-tpd8.onrender.com/)**

You can enter the required house features and get the predicted house price directly through the web application.

---

## 📁 Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── mlr.pkl
├── dataset.csv
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

### File Description

| File/Folder            | Description                                    |
| ---------------------- | ---------------------------------------------- |
| `app.py`               | Flask application and prediction logic         |
| `mlr.pkl`              | Saved trained Multiple Linear Regression model |
| `dataset.csv`          | Dataset used for model development             |
| `templates/index.html` | Frontend HTML page                             |
| `static/style.css`     | Styling for the web application                |
| `README.md`            | Project documentation                          |

---

## ▶️ How to Run Locally

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
```

### 2. Navigate to the Project Directory

```bash
cd House-Price-Prediction
```

### 3. Install Required Libraries

```bash
pip install pandas numpy scikit-learn flask
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open the Application

After running the application, open the local address displayed in the terminal, usually:

```text
http://127.0.0.1:5000/
```

---

## 🎯 Project Objective

The main objective of this project is to develop a machine learning application that can predict house prices based on multiple input features.

The project provides practical understanding of the complete machine learning lifecycle:

**Data → Preprocessing → Training → Prediction → Evaluation → Deployment**

---

## 🔮 Future Improvements

* Improve prediction performance using additional relevant features
* Compare Multiple Linear Regression with other regression algorithms
* Perform advanced feature engineering
* Add data visualizations
* Improve the user interface
* Add more comprehensive model evaluation
* Implement additional preprocessing techniques
* Improve the deployment infrastructure

---

## 👨‍💻 Author

**Macha G R P Himavantha Reddy**

CSE Student | Machine Learning Enthusiast

---

## 📄 License

This project is created for **educational and learning purposes**.
