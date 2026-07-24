#math module
import random

def guess_no():
    rn = random.randint(1, 10)  
    attempts = 3

    while attempts > 0:
        no = int(input("Enter your guess (1-10): "))

        if no > rn:
            print("Your number is greater.")
        elif no < rn:
            print("Your number is smaller.")
        else:
            print("You won.")
            return  

        attempts -= 1
        print("Attempts left:", attempts)

    print("Game Over!")
    print("The correct number was:", rn)

guess_no()
