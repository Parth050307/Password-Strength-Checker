
<div align="center">

![Password Strength Checker Banner](assets/github-banner.png)

# 🔐 Password Strength Checker

### Analyze • Protect • Generate

A Python-based password security application featuring real-time password analysis, security recommendations, and cryptographically secure password generation through a modern cybersecurity dashboard.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-blue)
![Security](https://img.shields.io/badge/Security-Offline-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

</div>

---

## 📸 Application Preview

![Password Strength Checker Dashboard](screenshots/password-checker-dashboard.png)

---

## ✨ Features

### 🔍 Password Analysis
- Real-time password strength analysis.
- Password scoring based on five security checks.
- Password entropy calculation.
- Illustrative password-cracking time estimation.
- Common password detection.
- Repeated character detection.
- Predictable sequence detection.

### 🛡️ Security Recommendations
- Personalized suggestions for improving passwords.
- Warnings for commonly used passwords.
- Detection of weak password patterns.
- Strength classification: Weak, Medium, and Strong.

### 🔑 Secure Password Generator
- Cryptographically secure password generation using Python's `secrets` module.
- Adjustable password length from 8 to 32 characters.
- Uppercase and lowercase letters.
- Numbers and special characters.
- Copy generated passwords to clipboard.

### 🎨 User Interface
- Modern cybersecurity dashboard.
- Dark navy theme with blue and green accents.
- Live password analysis.
- Show/hide password functionality.
- Offline operation.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| CustomTkinter | Modern graphical interface |
| Regular Expressions | Password pattern detection |
| Secrets | Secure random password generation |
| Math | Entropy and crack-time calculations |
| String | Character sets for password generation |
| Git & GitHub | Version control and project hosting |

---

## 📁 Project Structure

```text
Password-Strength-Checker/
│
├── assets/
│   └── github-banner.png
│
├── screenshots/
│   └── password-checker-dashboard.png
│
├── main.py
├── password_engine.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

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

---

## 🔒 Security Notes

- Password analysis is performed locally on the user's computer.
- Passwords are not transmitted to external servers.
- Password generation uses Python's cryptographically secure `secrets` module.
- Entropy values are theoretical estimates based on character-set size and password length.
- Crack-time estimates use an illustrative guessing-rate assumption and are not real-world guarantees.
- The application does not store password history.

---

## 🎯 Project Objective

The objective of this project is to demonstrate practical password security concepts, Python GUI development, secure random password generation, modular programming, and basic cybersecurity awareness.

---

## 🚀 Future Improvements

- More advanced password pattern detection.
- Password strength testing with additional security rules.
- Unit testing for password analysis.
- Improved dashboard visualizations.
- Additional password generator customization.

---

## 👨‍💻 Developer

**Parth Jethwa**

Computer Engineering Student

GitHub: [@Parth050307](https://github.com/Parth050307)

---

## 📜 License

This project is available under the MIT License.

