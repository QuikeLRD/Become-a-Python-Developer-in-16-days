import os

#We use getcwd to get the path of the current project
path = os.getcwd()
print(path)

"""
We can change the the working directory with chdir
chdir doesn't give anything back, it just move us there
"""
os.chdir("Q:/enriq/Documents/Quike/Mecatronica/Programación/Python/Links outside")

os.makedirs("other")
os.rmdir("Example")
print(sorted(os.listdir()))


