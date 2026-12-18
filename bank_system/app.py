import os
from decimal import Decimal, InvalidOperation

from flask import Flask, flash, redirect, render_template, request, url_for
import mysql.connector

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")


def get_db_connection():
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise RuntimeError("DB_PASSWORD must be configured in the environment.")
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=password,
        database=os.getenv("DB_NAME", "bank_system"),
    )


def parse_amount(value, *, allow_zero=False):
    try:
        amount = Decimal(value)
    except (InvalidOperation, TypeError):
        raise ValueError("Enter a valid amount.")
    if not amount.is_finite() or amount < 0 or (not allow_zero and amount == 0):
        raise ValueError("Amount must be greater than zero.")
    return amount.quantize(Decimal("0.01"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/create_account", methods=["GET", "POST"])
def create_account():
    if request.method == "POST":
        account_number = request.form.get("account_number", "").strip()
        account_holder = request.form.get("account_holder", "").strip()
        try:
            initial_balance = parse_amount(request.form.get("initial_balance", "0"), allow_zero=True)
            if not account_number or not account_holder:
                raise ValueError("Account number and account holder are required.")
            conn = get_db_connection()
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO accounts (account_number, account_holder, balance) VALUES (%s, %s, %s)",
                    (account_number, account_holder, str(initial_balance)),
                )
                conn.commit()
                cursor.close()
            finally:
                conn.close()
        except ValueError as exc:
            flash(str(exc), "error")
            return redirect(url_for("create_account"))
        except mysql.connector.Error:
            app.logger.exception("Account creation failed")
            flash("Unable to create the account. Please try again.", "error")
            return redirect(url_for("create_account"))
        flash("Account created successfully.", "success")
        return redirect(url_for("index"))
    return render_template("create_account.html")


@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        account_number = request.form.get("account_number", "").strip()
        try:
            amount = parse_amount(request.form.get("amount", ""))
            conn = get_db_connection()
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE accounts SET balance = balance + %s WHERE account_number = %s",
                    (str(amount), account_number),
                )
                updated = cursor.rowcount
                conn.commit()
                cursor.close()
            finally:
                conn.close()
        except ValueError as exc:
            flash(str(exc), "error")
            return redirect(url_for("deposit"))
        except mysql.connector.Error:
            app.logger.exception("Deposit failed")
            flash("Unable to process the deposit. Please try again.", "error")
            return redirect(url_for("deposit"))
        flash("Deposit successful." if updated else "Account not found.", "success" if updated else "error")
        return redirect(url_for("index"))
    return render_template("deposit.html")


@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        account_number = request.form.get("account_number", "").strip()
        try:
            amount = parse_amount(request.form.get("amount", ""))
            conn = get_db_connection()
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "UPDATE accounts SET balance = balance - %s "
                    "WHERE account_number = %s AND balance >= %s",
                    (str(amount), account_number, str(amount)),
                )
                updated = cursor.rowcount
                conn.commit()
                cursor.close()
            finally:
                conn.close()
        except ValueError as exc:
            flash(str(exc), "error")
            return redirect(url_for("withdraw"))
        except mysql.connector.Error:
            app.logger.exception("Withdrawal failed")
            flash("Unable to process the withdrawal. Please try again.", "error")
            return redirect(url_for("withdraw"))
        flash(
            "Withdrawal successful." if updated else "Account not found or insufficient balance.",
            "success" if updated else "error",
        )
        return redirect(url_for("index"))
    return render_template("withdraw.html")


@app.route("/list_accounts")
def list_accounts():
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT account_number, account_holder, balance FROM accounts ORDER BY account_number")
        accounts = cursor.fetchall()
        cursor.close()
    finally:
        conn.close()
    return render_template("list_accounts.html", accounts=accounts)


if __name__ == "__main__":
    if not app.secret_key:
        raise RuntimeError("FLASK_SECRET_KEY must be configured before starting the application.")
    app.run(host="127.0.0.1", port=5000, debug=False)
