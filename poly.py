#polymorphism means same method behaves dtifferently

class Cat:
    def sound(self):
        print("meow")
class Dog:
    def sound(self):
        print("Bow")
c=Cat()
d=Dog()
c.sound()#same method name
d.sound()#same method name
#but diff outputs these is called polymorphism
