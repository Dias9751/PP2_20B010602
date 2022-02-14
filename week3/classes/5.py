class Account:
    pass

class account_ex(Account):
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, new_balance):
        self.balance += new_balance

    def withdraw(self, new_balance):
        if self.balance < new_balance:
            print("Your deposit doesn't have such money. Please, repeat your acts again")
        else:
            self.balance -= new_balance
            print("Operation have finished successfully")
    
    def show(self):
        return self.balance

text = input().split()
o = account_ex(text[0], int(text[1]))
print(o.show())

o.deposit(1000000000000)
o.deposit(500000000)
o.withdraw(1000000000000000000)
o.withdraw(50000000)
o.deposit(300000000)
o.deposit(200000000)
print(o.show())
