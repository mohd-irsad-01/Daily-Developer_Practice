class BankAccount:
    def __init__(self, balance = 0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.__balance = balance

    def deposite(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero")
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        
        self.__balance -= amount
        print("Withdrawn:", amount)

    def display_balance(self):
        print("Current Balance:", self.__balance)

def main():
    try:
        account = BankAccount()

        print("Account Created")
        account.deposite(2000)
        account.withdraw(500)
        account.display_balance()
    except ValueError as error:
        print("Error:", error)

if __name__=="__main__":
    main()
