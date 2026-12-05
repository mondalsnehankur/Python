"""Safe transaction runner with exception handling (Q2(b))."""

from .exceptions import BankError


def perform_transaction(account, action, amount):
    """
    Perform 'deposit' or 'withdraw' on an account, handling errors.

    Returns:
        bool: True if the transaction succeeded, False otherwise.
    """
    operations = {"deposit": account.deposit, "withdraw": account.withdraw}
    try:
        operation = operations[action]            # KeyError for unknown action
        new_balance = operation(amount)
    except BankError as error:                    # invalid amount / insufficient funds
        print(f"  [ERROR] {action.capitalize()} of {amount!r} failed -> {error}")
        return False
    except KeyError:
        print(f"  [ERROR] Unknown transaction type: {action!r}")
        return False
    else:
        print(f"  [OK]    {action.capitalize()} of {amount} done. New balance: {new_balance:.2f}")
        return True
