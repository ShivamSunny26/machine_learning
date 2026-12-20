# Banking System — Python & Flask Practice Project

A small banking application built with **Python, Flask, and MySQL**. This repository demonstrates basic account management and balance operations through a server-rendered web interface.

> **Repository note:** The repository is currently named `machine_learning`, but its source code is a banking application. It does not contain machine-learning models, training pipelines, or ML notebooks. The README documents the code that is actually present.

## Features

- Create a bank account with an initial balance.
- Deposit money into an existing account.
- Withdraw money only when the account has sufficient funds.
- View the list of accounts and their balances.
- Validate monetary input using Python's `Decimal` type.
- Use parameterized SQL queries for database operations.
- Keep database credentials and the Flask secret in environment variables.

## Tech stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Flask | Web framework and routes |
| MySQL | Persistent account storage |
| mysql-connector-python | MySQL connectivity |
| HTML / Jinja templates | Server-rendered pages |

## Project structure

```text
.
├── bank_system/
│   ├── app.py
│   ├── bank_system.py
│   └── templates/
│       ├── index.html
│       ├── create_account.html
│       ├── deposit.html
│       ├── withdraw.html
│       └── list_accounts.html
├── .env.example
├── .gitignore
└── requirements.txt
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ShivamSunny26/machine_learning.git
cd machine_learning
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create a database and the table expected by the application:

```sql
CREATE DATABASE bank_system;
USE bank_system;

CREATE TABLE accounts (
    account_number VARCHAR(50) PRIMARY KEY,
    account_holder VARCHAR(255) NOT NULL,
    balance DECIMAL(12, 2) NOT NULL DEFAULT 0.00
);
```

Make sure your MySQL server is running and that the configured database user has permission to access this database.

### 5. Configure environment variables

Use `.env.example` as a reference. Create your own environment variables in your terminal or configure them through your IDE. The project does not load a `.env` file automatically, so install and configure a dotenv loader separately if you want that workflow.

Required variables:

| Variable | Description |
| --- | --- |
| `FLASK_SECRET_KEY` | A long, random secret used by Flask sessions |
| `DB_HOST` | MySQL host (defaults to `localhost`) |
| `DB_USER` | MySQL username (defaults to `root`) |
| `DB_PASSWORD` | MySQL password |
| `DB_NAME` | Database name (defaults to `bank_system`) |

**PowerShell example:**

```powershell
$env:FLASK_SECRET_KEY = "replace-with-a-long-random-secret"
$env:DB_HOST = "localhost"
$env:DB_USER = "root"
$env:DB_PASSWORD = "your-local-mysql-password"
$env:DB_NAME = "bank_system"
```

Do not commit real credentials or secrets to Git.

### 6. Run the application

```bash
cd bank_system
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Core account logic

The `BankAccount` class in `bank_system/bank_system.py` provides in-memory account operations:

- `deposit(amount)`
- `withdraw(amount)`
- `get_balance()`

The Flask application in `bank_system/app.py` separately performs account operations against MySQL.

## Limitations and security

This is an educational project, **not production banking software**. It currently lacks important safeguards, including:

- User authentication and role-based authorization.
- A transaction ledger and reliable transaction history.
- CSRF protection and comprehensive request security controls.
- Audit logging, reconciliation, and production monitoring.
- Production-grade concurrency and financial transaction handling.

Do not use real customer information, credentials, or money with this application.

If credentials or secrets were committed in the past, rotate them. Removing a secret from the current files does not remove it from Git history.

## Author

**Shivam Kumar**

- GitHub: [@ShivamSunny26](https://github.com/ShivamSunny26)

---

*This project is maintained as a Python and Flask learning exercise.*
