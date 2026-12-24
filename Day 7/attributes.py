class Bird:
    wings = True

    def __init__(self, color, species):
        self.color = color
        self.species = species


my_bird = Bird(color = "red", species = "toucan")
my_bird.color = "black"
print(my_bird.color)
print(my_bird.species)
print(f"Mi bird is a {my_bird.species}, "
      f"and it is {my_bird.color}")
print(my_bird.wings)


