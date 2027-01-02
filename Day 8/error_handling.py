def addition():
    n1 = int(input("Ingrese un numero: "))
    n2 = int(input("Ingrese otro numero: "))
    print(n1 + n2)
    print("Thanks for adding ")

try:
    addition()
except TypeError:
     print("You can't add text to numbers")
except ValueError:
    print("That is not a number")
except Exception:
    print("There is an internal error")

else:
    print("You did great")

finally:
    print("That's all")