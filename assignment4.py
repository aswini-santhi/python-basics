import random

secret = random.randint(1, 50)

while True:
    guess = int(input("Guess a number: "))

    if guess == secret:
        print("Correct Guess!")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")