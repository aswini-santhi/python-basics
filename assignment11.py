a = set()

n = int(input("How many numbers? "))

for i in range(n):
    x = int(input("Enter number: "))
    a.add(x)

print("Unique values:", a)