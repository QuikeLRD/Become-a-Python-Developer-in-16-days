age = 16
school_grade = 9

if age < 18:
    print('You are minor')
    if school_grade >= 7:
        print('Passed')
    else:
        print('Failed')
else:
    print('You are an adult')