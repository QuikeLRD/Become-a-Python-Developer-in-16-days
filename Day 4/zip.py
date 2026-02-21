names = ['Hanna', 'Bruce', 'Tony']
ages = [65, 29, 42]
cities = ['New York', 'London', 'Berlin']

combination = list(zip(names, ages, cities))

for name, age, city in combination:
    print(f'The name {name} has age {age} years old and lives in {city}')
    
    