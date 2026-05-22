class Animal:
    def __init__(self,name,color,breed,type):
        self.name=name
        self.color=color
        self.breed=breed
        self.type=type
    def eat(self):
        print("eating")
class Dog(Animal):
    def __init__(self,name,color,breed,type):
        super().__init__(name,color,breed,type)
d1=Dog("lab","blue","harbi","frndly")
print(d1.name)
print(d1.breed)
d1.eat()