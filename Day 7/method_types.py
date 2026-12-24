class Bird:
    wings = True

    def __init__(self, color, species):
        self.color = color
        self.species = species

    def chirp(self):
        print(f"Tweet, I am {self.color}")

    def fly(self, feet):
        print(f'It flies {feet} feet high')
        self.chirp()

    def paint_black(self):
        self.color = "black"
        print(f"Now it is {self.color}")

    @classmethod
    def lay_eggs(cls, number):
        print(f'It laid {number} eggs')
        #class method can't use self. but it can change attributes
        cls.wings = False

    @staticmethod
    def look():
        print("The bird looks")


tweety = Bird("yellow", "canary")

tweety.fly(164)
print(tweety.color)
tweety.paint_black()
print(tweety.color)
tweety.wings = False
print(tweety.wings)
print(Bird.wings)

#Decorator does not need and object to work
Bird.lay_eggs(3)
tweety.look()

Bird.look()
