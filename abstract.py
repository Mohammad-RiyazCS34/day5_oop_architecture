from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class Phonepay(Payment):
    def pay(self,amount):
        print("paid:",amount)
p1=Phonepay()
p1.pay(500)

#WITHOUT ABSTRACT
class Payment:
    def pay(self,amount):
        pass
class Phonepay(Payment):
    def pay(self,amount):
        print(amount,"paid")
p1=Phonepay()
p1.pay(5000)
#there will be no change
'''THEN WHY ABSTRACTION:
BECAUSE abstraction enforces rules'''
print("------------------------------")
#problem without abstraction :
class Payment:
    def pay(self,amount):
        pass
class Phonepay(Payment):
        pass
p1=Phonepay()
p1.pay(5000)
#no output
#this is dengeriours in big projects

#with abstract class:
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class Phonepay(Payment):
        pass
p1=Phonepay()
p1.pay(5000)
''' here we get typeerror
it forces child classes to implement req methods'''

