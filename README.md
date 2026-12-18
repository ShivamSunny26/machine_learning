# Legacy Banking System Exercise

This repository contains an early Flask/MySQL banking exercise. **Despite the repository name, the code here is a banking application, not a machine-learning project.** The repository name should be corrected or the repository archived to avoid misleading visitors.

For the cleaned banking application documentation, see [Bank](https://github.com/ShivamSunny26/Bank).

## Included functionality

- Create demo accounts.
- Deposit funds.
- Withdraw funds with a sufficient-balance check.
- List account records.
- Practice basic in-memory account modelling with Python classes.

## Technology

- Python
- Flask
- MySQL
- mysql-connector-python

## Structure

```text
.
├── bank_system/
│   ├── app.py
│   ├── bank_system.py
│   └── templates/
├── .env.example
├── .gitignore
└── requirements.txt
```

## Local setup

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
pip install -r requirements.txt
```

Set the environment variables listed in `.env.example` in your shell, create a MySQL database and an `accounts` table, then run the app from the `bank_system/` directory:

```bash
python app.py
```

## Important limitations

This is a learning exercise, not a real banking system. It does not provide authentication, authorization, a transaction ledger, audit controls or production-grade financial safeguards. Do not use real financial or personal data.

Database credentials and the Flask secret were previously committed to this repository. Rotate any exposed credentials and secrets. Removing them from current source files does not remove them from Git history.

## Author

**Shivam Kumar** · [GitHub](https://github.com/ShivamSunny26)
