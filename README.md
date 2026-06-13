# 🏦 Smart Bank Management System

A modern Bank Management System built using **Python, Streamlit, SQLite, Bcrypt, Pandas, and Plotly**.

This project allows users to create bank accounts, securely log in, deposit and withdraw money, view transaction history, analyze spending patterns, and provides an admin dashboard for managing users.

---

## 🚀 Features

### User Features

* Create a new bank account
* Secure login using Account Number and PIN
* PIN hashing using Bcrypt
* Deposit money
* Withdraw money
* View account balance
* View transaction history
* Logout functionality

### Analytics Features

* Spending analysis using charts
* Deposit vs Withdrawal visualization
* Basic AI spending insights

### Admin Features

* Admin login using Account Number and PIN
* View all registered users
* Monitor account balances

### Security Features

* PIN encryption using Bcrypt
* SQLite database storage
* Fraud alert for large withdrawals

---

## 🛠 Technologies Used

* Python 3.11+
* Streamlit
* SQLite
* Pandas
* Plotly
* Bcrypt

---

## 📂 Project Structure

```text
Bank_Management_System/
│
├── app.py
├── requirements.txt
├── bank.db
└── README.md
```

---

## ⚙ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Bank_Management_System
```

### 2. Create Virtual Environment

```bash
python -m venv ai_env
```

### 3. Activate Environment

Windows:

```bash
ai_env\Scripts\activate
```

Linux/Mac:

```bash
source ai_env/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 👤 User Workflow

1. Register a new account.
2. Receive a unique Account Number.
3. Log in using Account Number and PIN.
4. Deposit money.
5. Withdraw money.
6. View transaction history.
7. Analyze spending patterns.

---

## 🛡 Admin Workflow

1. Create an account with Admin privileges.
2. Log in using Account Number and PIN.
3. Access Admin Dashboard.
4. View all registered users.
5. Monitor balances and activity.

---

## 📊 Future Enhancements

* PDF Bank Statements
* Email Notifications
* OTP Verification
* Account Transfer Feature
* Loan Management System
* AI Fraud Detection
* Face Recognition Login
* Cloud Database Integration

---

## 🎯 Learning Outcomes

This project demonstrates:

* Database Management using SQLite
* Authentication and Security
* Streamlit Web Application Development
* Data Visualization with Plotly
* Object-Oriented Programming in Python
* Banking System Workflow Design

---

## 👨‍💻 Author

**Divyanshi Agarwal**

B.Tech CSE (AI & Data Science)

Graphic Era Deemed to be University
