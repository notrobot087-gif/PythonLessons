

class BankAccount():
    def __init__(self,owner,balance=0,currency="USD",is_frozen=False):
        self.owner=owner
        self.currency=currency
        self.balance=balance
        self.frozen=is_frozen
        self.history=[]

    def deposit(self,amount):
        if amount==0 or self.frozen==True:
            return "Amount is less than minimum or balance is frozen"
        else:
            self.balance+=amount
            self.history.append(f"+{amount } {self.currency}")

    def withdraw(self,amount):
        if amount>self.balance:
            return "balance has not enough money"
        if self.frozen==True:
            return "Bank Account is frozen"
        else:
            self.balance-=amount
    def transfer_to(self,other_account,amount):
        self.withdraw(amount)
        other_account.deposit(amount)
        self.history.append(f"-{amount}  {self.currency}")

    def frozen(self):
        if self.frozen==True:
            return "frozen"
        if self.frozen==False:
            return "active"
    def toggle_freeze(self):
        if self.frozen==True:
            self.frozen = False
        else:
            self.frozen=True
    def __str__(self):
        return "$"*15+"BANK ACCOUNT INFO"+"$"*15+(f"\nOwner:{self.owner} \nBalance:{self.balance} \nCurrency:{self.currency} \nYour account is{BankAccount.frozen(self)} \nHistory{self.history}")

a=BankAccount("Matin",670,"USD",False)
b=BankAccount("Husein",1000,"USD",False)
a.transfer_to(b,70)
print(b.__str__())
print(a.__str__())