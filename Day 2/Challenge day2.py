name = input("What is your name?: ")
sells = float(input("How much you have sold this month?: "))
commissions = round((sells * 13)/100,2)
print(f'Hi {name} the amount of your commissions are: ${commissions}')

