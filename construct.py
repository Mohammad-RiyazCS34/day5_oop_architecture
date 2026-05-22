#constructor(__init__)
'''problem with current code
suppose:
m1=Mobile()
m2=Mobile()
both mobiles become same
but real mobile differd:
samsung
apple
oneplus
so we need dynamic values
thats why constructor exist'''

'''
constructor is a special function:
__init__()
it automatically runs when obj is created
'''

#program:
class Mobile:
    def __init__(self,brand):
        self.brand=brand
m1=Mobile("samsung")
print(m1.brand)

#What is self:
'''self means current object
Easy understanding
obj             self becomes
m1              m1
m2              m2
'''

class Student:
    def __init__(self,name):
        self.name=name
s1=Student("riyaz")
print(s1.name)