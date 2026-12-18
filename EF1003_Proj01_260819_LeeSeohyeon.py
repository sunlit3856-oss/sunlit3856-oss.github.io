
import random #to print random news later
from datetime import datetime #show today date real time
password = 261021
total_coin = 200000  #starting value that user already has


gift = {
    1: {"name": "5,000 Mobile Gift Card", "price": 7000, "stock": 3},
    2: {"name": "10,000 Mobile Gift Card", "price": 14000, "stock": 3},
    3: {"name": "20,000 Mobile Gift Card", "price": 28000, "stock": 3},
    4: {"name": "Iced Caffe Americano (Tall)", "price": 7520, "stock": 3},
}
headlines = [
    "Bitgaram-dong, Naju Flooded After Just 1 Hour of Heavy Rain",
    "KENTECH Library to Open in Early October",
    "Fig Production in Jeonnam Surges This Year",
]

while True: 
    steps = (input('How much did you walk today?'))
    if steps.isdigit(): #if it is not integer, reject.
        steps = int(steps)
        break
    else:
        print('Please enter your step count in numbers only.')

history = [] #it will be saved until program ends

def unlock():
    print(f'steps: {min(steps, 10000)}') #max steps is 10000 per day. 
    print('news', random.choice(headlines)) #pick random headlines from the list. 
    now = datetime.now()
    print(now.strftime("%Y-%m-%d")) #It means express year, month, day. 
    while True:                                  
        your = int(input('password: '))
        if your == password:                    
            print('unlock!')
            break
        print('wrong!')


def cashwalk(steps):
    return min(steps, 10000) // 100


def gift_list():
    for num in gift:                            
        if gift[num]["stock"] == 0:
            print(f'{num}. {gift[num]["name"]} : out of stock')
        else:
            print(f'{num}. {gift[num]["name"]} : {gift[num]["price"]}P ({gift[num]["stock"]})')


def shop():
    global total_coin
    print('\n=== shop ===')
    total_coin += cashwalk(steps)
    print(f'current coin: {total_coin}')
    while True:
        gift_list()
        choice = int(input('Select item number (Enter 0 to quit):'))
        if choice == 0:
            break #exit
        if choice not in gift:
            print('invalid number')
        elif gift[choice]["stock"] == 0:
            print('out of stock')
        elif total_coin < gift[choice]["price"]:
            print('lack coins')
        else:
            total_coin -= gift[choice]["price"]
            gift[choice]["stock"] -= 1
            history.append(gift[choice]["name"])   #add to the list
            print('purchaed:', gift[choice]["name"])
            print(f'Remaining cash: {total_coin}')

unlock()
shop()

print('\n=== shopping list ===')
for item in history:
    print('-', item)
print(f'current cash: {total_coin}') #last operation