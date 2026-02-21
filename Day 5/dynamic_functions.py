numbers = [1, 2, 45, 22, 11, 5, 20, 14]

def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count += 1
        else:
            pass
    return count

print(count_even(numbers))
