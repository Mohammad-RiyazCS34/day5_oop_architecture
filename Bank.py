class Bank:
    def __init__(self,name):
        self.name=name
        self.__balance=50000 #encapsulation
    def checkbalance(self):
        print("balance is:",self.__balance)
    def deposit(self,amount):
        self.__balance+=amount
        print(amount,"deposited")
    def withdraw(self,amount):
        self.__balance-=amount
        print(amount,"is withdrawed")
b1=Bank("riyaz")
b1.checkbalance()
b1.deposit(2000)
b1.withdraw(1000)
b1.checkbalance()

    