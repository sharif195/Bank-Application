class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Deposit Amount!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")

    def check_balance(self):
        print(f"Available Balance: ${self.balance:.2f}")

    def display(self):
        print("\n----- Account Details -----")
        print("Account Number :", self.acc_no)
        print("Account Holder :", self.name)
        print(f"Balance        : ${self.balance:.2f}")
        print("----------------------------")


# Main Program
print("===== BANK APPLICATION =====")

acc_no = input("Enter Account Number: ")
name = input("Enter Account Holder Name: ")
balance = float(input("Enter Initial Balance: "))

account = BankAccount(acc_no, name, balance)

while True:
    print("\n===== MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Account Details")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter Deposit Amount: "))
        account.deposit(amount)

    elif choice == 2:
        amount = float(input("Enter Withdrawal Amount: "))
        account.withdraw(amount)

    elif choice == 3:
        account.check_balance()

    elif choice == 4:
        account.display()

    elif choice == 5:
        print("Thank you for using Bank Application.")
        break

    else:
        print("Invalid choice! Please try again.")
