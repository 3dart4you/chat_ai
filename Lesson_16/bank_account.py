class BankAccount:
    def __init__(self, a_id, name):
        self.account_id = a_id
        self.account_name = name
        self.account_balance = 0

    def report(self):
        print(f'{self.account_name} currently has ${self.account_balance} on the account.')

    def deposit(self, amount):
        self.account_balance += amount

    def withdraw(self, amount):
        if self.account_balance >= amount >= 0:
            self.account_balance -= amount
        else:
            print(f"You can't withdraw this amount. Your balance is ${self.account_balance}")

    def transfer(self, receiver, amount):
        if self.account_balance >= amount >= 0:
            self.account_balance -= amount
            receiver.account_balance += amount
        else:
            print(f"You can't send this amount. Your balance is ${self.account_balance}")