client = {'name' : 'Federico',
          'age' : 46,
          'occupation' : 'instructor',}

movie = {'title' : 'Matrix',
         'credits' : {'main star' : 'Keanu Reeves',
                       'director' : 'Lana and Lilly Wachowsky'} }

items = [client, movie, 'book']

for i in items:
    match i:
        case {'name' : name,
              'age' : age,
              'occupation' : occupation, }:
            print("It is a client")
            print(name, age, occupation)
        case {'title' : title,
              'credits' : {'main star' : main_star,
                           'director' : director,}}:
            print("This is a movie")
            print(title, main_star, director)
        case _:
            print("I don't know what this is")
