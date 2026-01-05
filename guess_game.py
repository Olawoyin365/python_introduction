#import random
#secret_number = random.randint(1, 10)
secret_number = 5
guess = int(input("Guess a number between 1 and 10: "))
match guess:
    case 1 | 10:
        if guess == secret_number:
            print("Congratulations, you guessed it!")
        elif guess > secret_number:
            print("Oops, your guess is a bit high. Try again!")
        else:
            print("Nope, your guess is a bit low. Give it another shot!")
    #case _:
        #print("Try again?")"""
