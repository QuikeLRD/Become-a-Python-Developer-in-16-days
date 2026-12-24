class Cow:
    def __init__(self, name):
        self.name = name

    def talk(self):
        print(f'{self.name} says moo')

class Sheep:
    def __init__(self, name):
        self.name = name
    def talk(self):
        for n in range(3):
            print(f'Baa {n + 1}')

cow1 = Cow("Mandy")
sheep1 = Sheep("Cloud")
cow1.talk()
sheep1.talk()

animals = [cow1, sheep1]
for animal in animals:
    animal.talk()

def animal_talks(animal):
    animal.talk()

animal_talks(cow1)
animal_talks(sheep1)


