import random

def random_game(rn, cnt):
    n = int(input())
    if n < rn and n<=20:
        print("Your guess is too low. Take a guess.")
        cnt += 1
        random_game(rn, cnt)
    elif n > rn and n<=20:
        print("Your guess is too high. Take a guess.")
        cnt += 1
        random_game(rn, cnt)
    elif n == rn:
        print("Good job, KBTU! You guessed my number in", cnt, "guesses!")
    else:
        print("You should choose less than 20")
        cnt += 1
        random_game(rn, cnt)

name = input("Hello! What is your name?")
print("Well", name + ", I am thinking of a number between 1 and 20.")
print("Take a guess.")
random_number = random.randrange(1, 20)
random_game(random_number, 0)