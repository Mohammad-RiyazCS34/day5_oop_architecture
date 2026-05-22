#inheritance:
'''means taking properties from another class
simple real time example:
suppose Animal:
can : eat, sleep
now Dog:
also can: eat,sleep
instead of rewriting:
Dog inherits Animal'''

#code:
class Animal:
    def eat(self):
        print("animal is eating")
class Dog(Animal):
    pass#pass means nothing inside class for now
d1=Dog()
d1.eat()

#types of inheritance:
'''
1.Single Inheritance:
one parent->one child


2.Multilevel Inheritance:
grand parent->parent->child


3.Multiple Inheritance:
one chile inherits from multiple parents
Father ─┐
        ├── Son
Mother ─┘


4.Hierarchical Inheritance:
one parent->multiple children
      Animal
      /    \
    Dog    Cat


5.Hybrid Inheritance:
combination of multiple inheritance types
example:
multiple + multilevel together
'''

#single
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    pass
d1=Dog()
d1.eat()

#multilevel:
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    def sleep(self):
        print("sleeping")
class Cat(Dog):
    pass
c1=Cat()
c1.eat()
c1.sleep()

#multiple:
class Animal:
    def eat(self):
        print("eating")
class Dog:
    def sleep(self):
        print("sleeping")
class Cat(Animal,Dog):
    pass
c1=Cat()
c1.eat()
c1.sleep()

#Hierarichal:
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    def sleep(self):
        print("sleeping")
class Cat(Animal):
    pass
c1=Cat()
c1.eat()

#hybrid:
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    def sleep(self):
        print("sleeping")
class Cat(Animal):
    pass
class Camel(Dog,Cat):
    pass
c1=Cat()
c1.eat()
d1=Camel()
d1.eat()
d1.sleep()