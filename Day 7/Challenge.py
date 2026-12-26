class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name


class Customer(Person):
    def __init__(self, first_name, last_name, account_number, balance=0):
        super().__init__(first_name, last_name)
        self.account_number = account_number
        self.balance = balance

    def __str__(self):
        return (f'Hello {self.first_name} {self.last_name}\n'
                f'Account number: {self.account_number}\t'
                f'Balance: {self.balance}\n')

    def deposit(self, amount):
        if amount <= 0:
            print("The amount must be greater than 0\n")
            return
        self.balance += amount
        print(f"Deposited: {amount}\n")

    def withdraw(self, amount):
        if amount <= 0:
            print("The amount must be greater than 0\n")
        elif amount > self.balance:
            print("Insufficient funds\n")
        else:
            self.balance -= amount
            print(f"Withdrawn: {amount}\n")


def create_customer():
    first_name = input("Write your first name: ")
    last_name = input("Write your last name: ")
    account_number = input("Account number: ")
    return Customer(first_name, last_name, account_number)


def make_movements(customer):
    while True:
        print("1)Deposit\t 2)Withdraw\t 3)Exit\n")
        movement = input("Choose your movement: ")

        match movement:
            case '1':
                customer.deposit(int(input("Amount to deposit: ")))
                print(customer)
            case '2':
                customer.withdraw(int(input("Amount to withdraw: ")))
                print(customer)
            case '3':
                print("Operation finished\n")
                break
            case _:
                print("Invalid option\n")


def start():
    customers = {}  # account_number -> Customer
    print("Welcome to python bank")

    while True:
        print("1)Create account\t 2)Make a movement\t 3)Exit\n")
        option = input("Choose an option to continue: ")

        match option:
            case '1':
                print("\nCreate a new account")
                customer = create_customer()
                if customer.account_number in customers:
                    print("That account number already exists\n")
                else:
                    customers[customer.account_number] = customer
                    print("Your account has been created successfully\n")
            case '2':
                account = input("Please enter your account number: ")
                if account in customers:
                    print(customers[account])
                    make_movements(customers[account])
                else:
                    print("We couldn't find an account with that number\n")
            case '3':
                print("Goodbye, thank you for your time")
                break
            case _:
                print("Invalid option\n")


start()