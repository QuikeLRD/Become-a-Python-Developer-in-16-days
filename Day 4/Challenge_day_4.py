from random import *

name  = input(f'Hello player please enter your name: ')

print(f'Well {name} I\'ve thought of a number between 1 and 100 and you \n '
     f'only have eight tries to guess it.')

user_number = 0
tries = 0
guess_number = randint(1,100)

while tries < 8:
    user_number = int(input("What number do you think it is? "))
    tries += 1

    if user_number < 1 | user_number > 100:
       print(f'Sorry {name} your number is out of the range')
    elif user_number < guess_number:
        print("The answer is wrong, you have chosen a lower number than the secret number")
    elif user_number > guess_number:
        print("The answer is wrong, you have chosen a higher number than the secret number")
    elif user_number == guess_number:
        print("The number is correct")
        break

if user_number == guess_number:
    print(f'You have won with {tries} tries')
else:
    print(f'Sorry {name} you have finished your attempts, the correct number was {guess_number}')


