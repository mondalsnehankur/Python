import re
class BankAccount:
    bank_name = "National Bank"
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self._holder_name = holder_name
        self.__balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount: must be greater than zero.")
        self.__balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self.__balance:.2f}")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount: must be greater than zero.")
        if amount > self.__balance:
            raise ValueError(f"Insufficient balance. Available: {self.__balance:.2f}")
        self.__balance -= amount
        print(f"Withdrawn {amount:.2f}. New balance: {self.__balance:.2f}")
    def display(self):
        print(f"Bank: {self.bank_name} | Account: {self.account_number} | "
              f"Holder: {self._holder_name} | Balance: {self.__balance:.2f}")
class Users(BankAccount):
    @staticmethod
    def main():
        c1 = BankAccount("ACC1001", "Aarav Sharma", 5000)
        c2 = BankAccount("ACC2001", "Priya Verma", 10000)
        mobiles = {c1.account_number: "9876543210", c2.account_number: "9123456789"}
        print("Public:", c1.account_number, "| Protected:", c1._holder_name)
        try:
            print(c1.__balance)
        except AttributeError:
            print("Private: __balance cannot be accessed directly")
        samples = [(c._holder_name, mobiles[c.account_number]) for c in (c1, c2)]
        samples.append(("Rohan123", "12345"))
        for name, mobile in samples:
            name_ok = re.fullmatch(r"(?=.*[A-Za-z])[A-Za-z ]+", name) is not None
            mobile_ok = re.fullmatch(r"[0-9]{10}", mobile) is not None
            print(f"Name {name!r}: {'Valid' if name_ok else 'Invalid'} | "
                  f"Mobile {mobile!r}: {'Valid' if mobile_ok else 'Invalid'}")
        account = None
        for attempt in range(1, 4):
            entered = input("Enter account number: ").strip().upper()
            for candidate in (c1, c2):
                if candidate.account_number == entered:
                    account = candidate
            try:
                if account is None:
                    raise LookupError(f"No account found with number {entered!r} (attempt {attempt}/3)")
                break
            except LookupError as error:
                print("Error:", error)
        if account is None:
            print("Too many wrong attempts.")
            return
        while True:
            choice = input("1.Deposit 2.Withdraw 3.Display 4.Exit: ").strip()
            if choice == "4":
                break
            try:
                if choice in ("1", "2"):
                    text = input("Amount: ")
                    try:
                        amount = float(text)
                    except ValueError:
                        raise ValueError(f"Invalid amount {text!r}: enter a number.")
                    account.deposit(amount) if choice == "1" else account.withdraw(amount)
                elif choice == "3":
                    account.display()
                else:
                    print("Choose 1, 2, 3 or 4.")
            except ValueError as error:
                print("Error:", error)
if __name__ == "__main__":
    Users.main()