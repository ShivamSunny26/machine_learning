from decimal import Decimal, InvalidOperation


class BankAccount:
    """In-memory representation of a demo bank account."""

    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = Decimal(str(balance))

    @staticmethod
    def _amount(value):
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, TypeError):
            raise ValueError("Enter a valid amount.")
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return amount.quantize(Decimal("0.01"))

    def deposit(self, amount):
        amount = self._amount(amount)
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        amount = self._amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance


class Bank:
    """In-memory collection of demo accounts."""

    def __init__(self):
        self.accounts = {}

    def load_accounts(self, cursor):
        cursor.execute("SELECT account_number, account_holder, balance FROM accounts")
        for account_number, account_holder, balance in cursor:
            self.accounts[account_number] = BankAccount(account_number, account_holder, balance)

    def create_account(self, account_number, account_holder, initial_balance=0):
        if account_number in self.accounts:
            return "Account already exists."
        self.accounts[account_number] = BankAccount(account_number, account_holder, initial_balance)
        return "Account created successfully."

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def list_accounts(self):
        return [
            (account_number, account.account_holder, account.balance)
            for account_number, account in self.accounts.items()
        ]
