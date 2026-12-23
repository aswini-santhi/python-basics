a = [10, 20, 5, 40, 30]

maximum = minimum = a[0]
total = 0

for n in a:
    if n > maximum:
        maximum = n
    if n < minimum:
        minimum = n
    total += n

avg = total / len(a)

print("Maximum:", maximum)
print("Minimum:", minimum)
print("Average:", avg)    