print("Let me think of a number between 1 to 50")
level=input("Choose the level of difficulty type easy or hard :")
import random
num=random.randint(1,50)
def func(number,guesses) :
    for i in range(guesses) :
        guess=int(input("Make a guess :"))
        if number==guess :
            print(f"Your guess is right... The answer was {guess}")
            return
        elif number>guess :
            print("Guess is too low")
            print("Guess again")
        else :
            print("Guess is too high")
            print("Guess again")
        print(f"You have {guesses-i-1} chances left")
    print("You are out of guesses.. You lose")

if level=="easy" :
    func(num,10)
elif level=="hard" :
    func(num,5)