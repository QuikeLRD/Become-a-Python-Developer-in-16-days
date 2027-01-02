def decorate_greeting(funtion):
    def another_function(word):
        print("Hello")
        funtion(word)
        print("Goodbye")

    return another_function

@decorate_greeting
def uppercase(text):
    print(text.upper())

@decorate_greeting
def lowercase(text):
    print(text.lower())

lowercase("Python")
uppercase("Python")

decorated_uppercase = decorate_greeting(uppercase)
uppercase("Federico")
decorated_uppercase("Federico")