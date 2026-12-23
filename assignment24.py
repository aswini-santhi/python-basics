import random

def roll(n):
    for i in range(n):
        print(random.randint(1, 6))

n = int(input("Enter number of rolls: "))
roll(n)