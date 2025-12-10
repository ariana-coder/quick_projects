from random import randint

while True:
    user_input = input('Do you want to roll the dice(y/n): ').lower()
    if user_input == 'n':
        print('Thank you for playing')
        break
    elif user_input == 'y':
        die1 = randint(1, 6)
        die2 = randint(1, 6)
        print(f'({die1}, {die2})')
    else:
        print('Invalid input')
