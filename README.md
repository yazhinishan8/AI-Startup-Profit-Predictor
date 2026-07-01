# 🚀 AI Startup Profit Predictor

An intelligent web application that helps estimate how much profit a startup could make based on its spending on Research & Development (R&D), Marketing, Administration, and business location.

Built using **Python, Streamlit, and Machine Learning (Multiple Linear Regression)** with an **R² Score of 98.81%**.

---

## 📌 About the Project

Every startup invests money in different areas such as Research & Development, Marketing, and Administration. Understanding how these investments affect future profit can help make better business decisions.

This application allows users to enter their estimated business expenses and select a business location. Based on this information, the Machine Learning model predicts the startup's expected profit instantly.

---

## ✨ Features

- 📈 Predicts startup profit instantly
- 💡 User-friendly web interface
- 🌍 Supports different business locations
- ⚡ Real-time predictions
- 🤖 Powered by Machine Learning
- 📊 High prediction performance (R² Score: **98.81%**)

---

## 🧠 How It Works

The Machine Learning model was trained using the **50 Startups Dataset**.

The application takes the following inputs:

- Research & Development Spend
- Administration Spend
- Marketing Spend
- Business Location

It then predicts the expected profit based on patterns learned from historical startup data.

---

## 📊 Model Performance

| Metric | Value |
|---------|-------|
| Algorithm | Multiple Linear Regression |
| Dataset | 50 Startups |
| R² Score | **98.81%** |

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Pickle

---

## 📂 Project Structure

```text
AI-Startup-Profit-Predictor/
│
├── app.py
├── MLR_model.pkl
├── 50_Startups.csv
├── requirements.txt
├── README.md
└── assets/
    ├── home.png
    └── prediction.png
```

---

## 📸 Application Screenshots

### Home Page

![Home](assets/home.png)

### Prediction Result

![Prediction](assets/prediction.png)

---

## 🚀 How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/AI-Startup-Profit-Predictor.git
```

2. Install the required libraries

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
streamlit run app.py
```

---

## 💼 Real-World Use Cases

- Startup founders planning investments
- Business students learning data analysis
- Entrepreneurs exploring financial planning
- Educational Machine Learning projects

---

## 👩‍💻 Author

**Yazhini Shan**

B.Tech Information Technology Student

Interested in Artificial Intelligence, Machine Learning, and building practical solutions using technology.

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.