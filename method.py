#method:
'''
class has:
    data-> variable
    action-> method'''

#example:
''' 
student has:
name->data
show details-> action
action becomes:
method'''

#code:
class Dog:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("the dog name is:",self.name)
d1=Dog("tuffy")
d1.show()

class Fan:
    def __init__(self,brand):
        self.brand=brand
    def rotate(self):
        print(self.brand,"fan is rotating")
f1=Fan("usha")
f1.rotate()

class Light:
    def __init__ (self,colour):
        self.colour=colour
    def glow(self):
        print("the colour of light is :",self.colour)
l1=Light("Red")
l1.glow()
#dont use same name for variable and method which causes confusion

class Car:
    def __init__ (self,brand):
        self.brand=brand
    def start(self):
        print(self.brand,"car started")
c1=Car("bmw")
c1.start()