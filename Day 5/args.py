from wsgiref.util import request_uri


def a_sum(*args):
    return sum(args)

print(a_sum(10, 5, 6, 6, 3, 1))


def sum_squares(*squares):
    total = 0
    for square in squares:
        total += square ** 2
    return total

result = sum_squares(2, 5, 6, 2, 1)
print(result)

def absolute_sum(*args):
    total = 0
    for number in args:
        total += abs(number)
    return total

print(absolute_sum(-2, 10, -3))

def personal_numbers(name, *values):
    sum_numbers = 0
    for number in values:
        sum_numbers += number
    return print(f'{name}, the sum of your numbers is {sum_numbers}')


personal_numbers('Marcos',50,20,10)


#Exercise 2

def list_attributes(**kwargs):
    return list(kwargs.values())

print(list_attributes(eyes = 'blue', age = 5, size = 1.60))

#Exercise 3
def describe_person(name, **kwargs):
    print(f'Characteristics of {name}:')
    for key, value in kwargs.items():
        print(f'{key}: {value}')

print(describe_person("Ash", eye_color="blue", hair_color="blonde"))


