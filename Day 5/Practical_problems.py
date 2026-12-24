#Problem 1
def return_distincts(a, b, c):
    if a + b + c > 15:
        result = max(a, b, c)
    elif a + b + c < 10:
        result = min(a, b, c)
    elif a + b + c >= 10 & a + b + c <= 15:
        result = (a + b + c)
    return result

print(return_distincts(51,10,230))
print(return_distincts(20,5,7))
print(return_distincts(5,7,1))

#Problem 2
def nameGiven(word):
    mylist = list(set(word))
    mylist.sort()
    return mylist

print(nameGiven("engage"))
print(nameGiven("entertaining"))
print(nameGiven("Midnight"))

#Problem 3
def twiceCero(*args):
    listArgs = list(args)
    zero = any(listArgs[i] == 0 and listArgs[i+1] == 0 for i in range (len(listArgs)-1))

    return zero

print(twiceCero(1,0,0,4,4,1,0))

def neighboring_zeros(*args):
    counter = 0
    for n in args:
        if counter + 1 == len(args):
            return False
        elif args[counter] == 0 and args[counter + 1] == 0:
            return True
        else:
            counter += 1
    return False

print(neighboring_zeros(1,2,3,4,0,0))


#Problem 4
def count_primes(number_limit):
    prime_list = [2]
    iteration = 3
    if number_limit < 2:
        return 0
    while iteration <= number_limit:
        for number in range(3, iteration, 2):
            if iteration %number == 0:
                iteration += 2
                break
        else:
            prime_list.append(iteration)
            iteration += 2
    print(prime_list)
    return len(prime_list)

print(count_primes(50))



