
# 🔐 Password Strength Checker

A Python-based password security application featuring real-time password analysis and secure password generation through a modern cybersecurity dashboard.

## 📸 Application Preview

![Password Strength Checker Dashboard](screenshots/password-checker-dashboard.png)

## ✨ Features

- Real-time password strength analysis
- Password scoring based on five security checks
- Password entropy calculation
- Illustrative password-cracking time estimation
- Common password detection
- Repeated character detection
- Predictable sequence detection
- Personalized security recommendations
- Secure password generation using Python's `secrets` module
- Customizable password length (8–32 characters)
- Uppercase, lowercase, numbers and special characters
- Show/hide password functionality
- Copy password to clipboard
- Offline operation

## 🛠️ Technologies Used

- Python
- CustomTkinter
- Regular Expressions
- Secrets Module
- Math Module
- String Module
- Git and GitHub

## 📁 Project Structure

```text
Password-Strength-Checker/
│
├── main.py
├── password_engine.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── password-checker-dashboard.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Parth050307/Password-Strength-Checker.git
```

### 2. Navigate to the project directory

```bash
cd Password-Strength-Checker
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## 🔒 Security Notes

- Password analysis is performed locally.
- Passwords are not transmitted to external servers.
- Password generation uses Python's cryptographically secure `secrets` module.
- Entropy and crack-time values are theoretical estimates, not guarantees of real-world security.
- The application does not store password history.

## 🎯 Project Objective

The objective of this project is to demonstrate password security concepts, Python GUI development, secure random password generation, and modular software design.

## 👨‍💻 Developer

**Parth Jethwa**

Computer Engineering Student

GitHub: [Parth050307](https://github.com/Parth050307)

## 📜 License

This project is available under the MIT License.
