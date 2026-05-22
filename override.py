class Dog:
    def sound(self):
        print("bark")
class Cat(Dog):
    def sound(self):
        print("Meow")
c=Cat()
c.sound()
#here parent method is overrided by child method these is called method overriding
