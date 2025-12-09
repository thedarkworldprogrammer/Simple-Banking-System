import datetime

# DECORATOR FOR LOGGING
def decorator(func):
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        with open("bank_logs.txt", "a") as f:
            f.write(f"{datetime.datetime.now()} - {func.__name__} - {result}\n")
        return result
    return wrapper

# ACCOUNT CLASS
class Account:
    def __init__(self, balance=0):
        self.__balance = balance
        self.history = []

    def get_balance(self):
        return self.__balance

    @decorator
    def deposit(self, amount):
        if amount <= 0:
            return ("Deposit amount must be > 0!")

        self.__balance += amount
        msg = f"Deposited {amount}. New balance: {self.__balance}"
        self.history.append(msg)
        return msg

    @decorator
    def withdraw(self, amount):
        if amount <= 0:
            return ("Withdraw amount must be > 0!")

        if amount > self.__balance:
            return ("Insufficient balance!")

        self.__balance -= amount
        msg = f"Withdrew {amount}. New balance: {self.__balance}"
        self.history.append(msg)
        return msg

    def show_history(self):
        print("\n----- Transaction History -----")
        if not self.history:
            print("No transactions yet.")
        else:
            for h in self.history:
                print(h)
        print("--------------------------------\n")

if __name__ == "__main__":
    acc = Account(0)

    while True:
        print("\n===== Simple Banking System =====")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        try:
            if choice == "1":
                amt = int(input("Enter deposit amount: "))
                print(acc.deposit(amt))

            elif choice == "2":
                amt = int(input("Enter withdraw amount: "))
                print(acc.withdraw(amt))

            elif choice == "3":
                print("Current Balance: ", acc.get_balance())

            elif choice == "4":
                acc.show_history()

            elif choice == "5":
                print("Thank you for using the banking system!")
                break

            else:
                print("Invalid choice! Please enter between 1–5.")
        
        except ValueError as e:
            print("Error:", e)
