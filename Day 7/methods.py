class Bird:
    wings = True

    def __init__(self, color, species):
        self.color = color
        self.species = species

    def chirp(self):
        print(f"Tweet, I am {self.color}")

    def fly(self, feet):
        print(f'It flies {feet} feet high')

tweety = Bird("yellow", "canary")
tweety.chirp()
tweety.fly(164)
