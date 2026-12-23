s = input("Enter a sentence: ")

count = 0

for ch in s:
    if ch.lower() in "aeiou":
        count += 1

print("Length:", len(s))
print("Vowels:", count)
print("Reverse:", s[::-1])