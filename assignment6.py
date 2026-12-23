a = [10, 20, 30, 40, 50]

avg = sum(a) / len(a)

print("Average:", avg)
print("Numbers greater than average:")

for n in a:
    if n > avg:
        print(n)