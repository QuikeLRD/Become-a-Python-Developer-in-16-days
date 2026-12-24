#HANGMAN GAME
import random

def start():
    option = 'x'
    print('Welcome to Hangman game\n')
    while option not in 'aA':
        option = input('Please clic a to choose a random word: ')
    return option

def choose_work():
    words = ['car', 'dog', 'history', 'lion', 'complicated', 'musician', 'newspaper', 'mountain', 'spain', 'argentina', 'mexico', 'holidays']
    myWord = random.choice(words)
    dashes = len(myWord)
    dashWord = '_' * dashes
    size = len(dashWord)
    return myWord, dashWord

def ask_letter():
    alphabet = ['a', 'b' ,'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z' ]
    letter = 1
    while letter not in alphabet:
        letter = input('Please enter a letter in lowercase: ')
    return letter

def validate(answer):
    valid = False
    if answer in word:
        valid = True
    else:
        valid = False
    return valid

def replace(theWord, theLetter, theDashword):
    position =  theWord.find(theLetter)
    wordList = list(theDashword)
    for i, char in enumerate(theWord):
        if char == theLetter:
            wordList[i] = theLetter
    wordList[position] = theLetter
    newWord = ''.join(wordList)
    print(newWord)
    return newWord

gameOver = False
counterLife = 7
start()
word, dashWord = choose_work()
print(dashWord)
while not gameOver:
    print(f'Lives:{counterLife}')
    myLetter = ask_letter()
    print(myLetter)
    validation = validate(myLetter)
    if validation:
        dashWord = replace(word, myLetter, dashWord)
        if dashWord == word:
            print('Congratulations! You win!')
            gameOver = True
    else:
        print('Sorry the letter is not in word')
        print(dashWord)
        counterLife -= 1
        if counterLife == 0:
            print('You dont have more lives, You have lost')
            print('The hidden word was: ' + word)
            gameOver = True



