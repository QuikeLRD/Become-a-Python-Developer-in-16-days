class Animal:
    def __init__(self, color, age):
        self.color = color
        self.age = age

    def born(self):
        print("This animal has borne")

class Bird(Animal):
    pass

class Mammal(Animal):
    pass

tweety = Bird("yellow", 2)
tweety.born()
print(tweety.color)