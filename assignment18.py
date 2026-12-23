def add(a, b):
    return a+b

def sub(a, b):
    return a-b

def mul(a, b):
    return a*b

def div(a, b):
    return a/b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1.Add  2.Subtract  3.Multiply  4.Divide")
ch = int(input("Enter choice: "))

if ch == 1:
    print(add(a, b))
elif ch == 2:
    print(sub(a, b))
elif ch == 3:
    print(mul(a, b))
elif ch == 4:
    if b != 0:
        print(div(a, b))
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")