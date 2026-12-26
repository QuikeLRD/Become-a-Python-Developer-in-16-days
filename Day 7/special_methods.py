class CD:
    def __init__(self, artist, title, songs):
        self.artist = artist
        self.title = title
        self.songs = songs

    def __str__(self):
        return f"{self.title} by {self.artist}"

    def __len__(self):
        return self.songs

    def __del__(self):
        print(f'{self.title} was deleted')

my_cd = CD("Pink Floyd", "The Wall", 26)
print(len(my_cd))
del my_cd