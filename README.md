# HR Vault: Secure Employee Financial System
**Developed by: Shan G. Silvestrece, BSIT 3B**

## 🛡️ Project Objective
This project demonstrates the implementation of **Symmetric Encryption** (Data at Rest protection) and **View-Level Access Controls** within a Django web application. It is designed to protect sensitive HR data, such as bank account numbers and salaries, ensuring that even if the database file is compromised, the sensitive information remains unreadable.

## 🚀 Features
* **AES-256 Encryption:** Sensitive fields are encrypted using `django-cryptography` before being stored in the SQLite database.
* **Authentication Bouncer:** Unauthorized users are redirected to a secure login page.
* **HR Dashboard:** A restricted view that decrypts and displays employee records only for authenticated staff.
* **Automated Attribution:** Tracks which HR user added each record using a `ForeignKey` relationship.

## 🛠️ Tech Stack
* **Framework:** Django 4.2 LTS (chosen for compatibility with cryptography utilities)
* **Database:** SQLite 3
* **Library:** `django-cryptography`
* **Environment:** Linux Debian

## 📦 Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/shan-silvestrece/HR-Vault-Security-System.git](https://github.com/shan-silvestrece/HR-Vault-Security-System.git)
   cd HR-Vault-Security-System
