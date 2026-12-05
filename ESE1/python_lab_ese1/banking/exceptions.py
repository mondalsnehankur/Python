"""Custom exceptions used by the banking package (Q2(b))."""


class BankError(Exception):
    """Base class for every banking-related error."""


class InvalidAmountError(BankError):
    """Raised when a transaction amount is not a positive finite number."""

    def __init__(self, amount):
        self.amount = amount
        super().__init__(
            f"Invalid transaction amount: {amount!r}. "
            "Amount must be a number greater than zero."
        )


class InsufficientFundsError(BankError):
    """Raised when a withdrawal exceeds the amount available."""

    def __init__(self, requested, available):
        self.requested = requested
        self.available = available
        super().__init__(
            f"Insufficient balance: requested {requested:.2f}, "
            f"available {available:.2f}."
        )
