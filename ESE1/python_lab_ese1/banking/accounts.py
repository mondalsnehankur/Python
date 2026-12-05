"""Account classes: BankAccount (base) and SavingsAccount (derived) - Q2(a)."""

import math

from .exceptions import InvalidAmountError, InsufficientFundsError


class BankAccount:
    """
    A basic bank account.

    Encapsulation:
      * balance is stored in a private (name-mangled) attribute __balance
      * account number and holder name are protected (_) and exposed
        through read-only / validated properties
      * balance changes only through deposit() / withdraw()
    """

    def __init__(self, account_number, holder_name, balance=0.0):
        self._account_number = account_number
        self._holder_name = holder_name
        self.__balance = 0.0
        if balance:                      # opening balance goes through validation
            self._validate_amount(balance)
            self.__balance = float(balance)

    # ---------- read-only access (getters) ----------
    @property
    def account_number(self):
        return self._account_number

    @property
    def holder_name(self):
        return self._holder_name

    @property
    def balance(self):
        return self.__balance

    # ---------- helpers ----------
    @staticmethod
    def _validate_amount(amount):
        """Raise InvalidAmountError unless amount is a positive finite number."""
        if (isinstance(amount, bool) or not isinstance(amount, (int, float))
                or not math.isfinite(amount) or amount <= 0):
            raise InvalidAmountError(amount)

    def _max_withdrawable(self):
        """Hook: how much can be withdrawn. Subclasses may override."""
        return self.__balance

    # ---------- public operations ----------
    def deposit(self, amount):
        """Add money to the account."""
        self._validate_amount(amount)
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        """Remove money from the account."""
        self._validate_amount(amount)
        available = self._max_withdrawable()
        if amount > available:
            raise InsufficientFundsError(amount, available)
        self.__balance -= amount
        return self.__balance

    def account_type(self):
        return "Basic Account"

    def display_details(self):
        """Print account details."""
        print(f"  Account Type   : {self.account_type()}")
        print(f"  Account Number : {self.account_number}")
        print(f"  Holder Name    : {self.holder_name}")
        print(f"  Balance        : {self.balance:.2f}")

    def __str__(self):
        return f"{self.account_type()} #{self.account_number} ({self.holder_name})"


class SavingsAccount(BankAccount):
    """Inherits BankAccount; adds interest and a minimum balance rule."""

    def __init__(self, account_number, holder_name, balance=0.0,
                 interest_rate=4.0, minimum_balance=500.0):
        super().__init__(account_number, holder_name, balance)
        self._interest_rate = interest_rate          # percent per year
        self._minimum_balance = minimum_balance

    def _max_withdrawable(self):
        """Overridden: must keep the minimum balance."""
        return max(0.0, self.balance - self._minimum_balance)

    def add_interest(self):
        """Credit one year of interest."""
        interest = self.balance * self._interest_rate / 100
        if interest > 0:
            self.deposit(interest)
        return interest

    def account_type(self):
        return "Savings Account"

    def display_details(self):
        super().display_details()
        print(f"  Interest Rate  : {self._interest_rate}%")
        print(f"  Minimum Balance: {self._minimum_balance:.2f}")
