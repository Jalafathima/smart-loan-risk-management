# 💳 Smart Loan Risk Management System

A web-based application built using FastAPI to analyze and manage loan risk efficiently.  
This system helps in evaluating loan applications, categorizing risk levels, and managing loan approvals.

---

## 🚀 Features

- 🔐 Admin Login System
- 📊 Loan Risk Prediction (Low / Medium / High)
- ➕ Add Loan Details
- ✏️ Update Loan Status (Approve / Reject)
- ❌ Delete Loan Records
- 📈 Dashboard with Risk Analysis
- 📥 Export Loan Data as CSV
- 🗂️ Session Management

---

## 🛠️ Technologies Used

- **Backend:** FastAPI
- **Database:** MySQL (XAMPP)
- **ORM:** SQLAlchemy
- **Frontend:** HTML, CSS, JavaScript (Jinja2 Templates)
- **Server:** Uvicorn

---

## 📁 Project Structure


smart-loan-risk-management/
│
├── main.py # FastAPI main application
|
├── database.py # Database connection and schema
|
├── model.py # ML model logic (if used)
|
├── loan_model.pkl # Trained model file
|
├── requirements.txt # Dependencies
|
│
├── templates/ # HTML files
│ ├── login.html
│ └── dashboard.html
│
├── static/ # CSS, JS files
│
└── .gitignore


---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

git clone https://github.com/your-username/smart-loan-risk-management.git

cd smart-loan-risk-management


---

### 2️⃣ Install Dependencies

pip install -r requirements.txt


---

### 3️⃣ Setup Database (XAMPP)

- Start Apache & MySQL in XAMPP
- Open phpMyAdmin
- Create database: `loan_db`

---

### 4️⃣ Run the Application

uvicorn main:app --reload


---

### 🌐 Access Application
Open browser:

http://127.0.0.1:8000


---

## 🔑 Login Credentials


Username: admin
Password: 1234


---

## 📊 Risk Calculation Logic

Risk is calculated using:


probability = (loan_amount / income) + (dti / 100)


- **Low Risk:** probability < 0.5  
- **Medium Risk:** 0.5 ≤ probability < 1  
- **High Risk:** probability ≥ 1  

---

## 📥 Export Feature

- Download all loan data as a CSV file
- Useful for reporting and analysis

---

## 📌 Future Enhancements

- 🤖 AI-based risk prediction
- 📱 Mobile responsive UI
- 📊 Advanced analytics dashboard
- 🔐 Role-based authentication

---

## 👩‍💻 Author

**Jala Fathima M**  
Computer Science Engineering Student  

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
