# 🏠 House Price Prediction Web App

A Machine Learning web application that predicts house prices based on house features.

Built using **Python, Scikit-learn, Flask, HTML, and CSS**.

---

## 🚀 Features

✅ House price prediction using Machine Learning  
✅ Data preprocessing pipeline  
✅ Handles missing values and feature transformation  
✅ Flask backend API  
✅ Interactive web interface  
✅ Model saved and loaded using Joblib  

---

## 📌 Project Workflow

Dataset  
↓  
Data Cleaning  
↓  
Exploratory Data Analysis (EDA)  
↓  
Feature Engineering  
↓  
Model Training  
↓  
Model Evaluation  
↓  
Save Model (.pkl)  
↓  
Flask API  
↓  
Frontend UI  

---

## 🛠 Tech Stack

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Random Forest Regressor
- Pandas
- NumPy

### Frontend
- HTML
- CSS

### Visualization
- Matplotlib
- Seaborn
- Plotly

---

## 📂 Project Structure

```text
house-price-prediction/

│
├── app.py
├── house_price_model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│     └── index.html
│
├── static/
│     └── style.css
│
├── notebooks/
│     └── training.ipynb
│
└── dataset/
      └── train.csv
```

---

## ⚙ Installation

Clone repository:

```bash
git clone https://github.com/YOUR_USERNAME/house-price-prediction.git
```

Move into project:

```bash
cd house-price-prediction
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Run Application

Start Flask:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 📥 Input Features

Examples of features used:

- Overall Quality
- Living Area
- Garage Capacity
- Garage Area
- Basement Area
- Bathrooms
- Year Built
- Kitchen Quality
- Heating
- Utilities
- Sale Condition
- Building Type

---

## 📈 Model Output

The application predicts:

```text
Estimated House Price
```

---

## 🔮 Future Improvements

- Deploy publicly
- Add authentication
- Improve UI design
- Add visual analytics
- Generate downloadable reports

---

## 👩‍💻 Author

Shaheen N

Built as a Machine Learning + Flask project.
