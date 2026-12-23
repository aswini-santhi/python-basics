def celsius(c):
    return (c * 9/5) + 32

def fahrenheit(f):
    return (f - 32) * 5/9

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

ch = int(input("Enter choice: "))

if ch == 1:
    c = float(input("Enter Celsius: "))
    print("Fahrenheit:", celsius(c))
elif ch == 2:
    f = float(input("Enter Fahrenheit: "))
    print("Celsius:", fahrenheit(f))
else:
    print("Invalid choice")