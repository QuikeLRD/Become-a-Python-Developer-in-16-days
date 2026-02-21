from random import choice

secret_codes = [55, 20, 48]

def toss_coin():
    coin = ['Heads', 'Tails']
    coin_toss = choice(coin)
    return coin_toss

def luck(coin_toss, secret_codes):
    if coin_toss == 'Tails':
        print("List will self-destruct")
        secret_codes = []
        return secret_codes
    else:
        print("List was saved")
        return secret_codes


result = toss_coin()
print(result)

my_newlist = luck(result,secret_codes)
print(my_newlist)




