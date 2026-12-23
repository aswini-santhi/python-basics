import string

def remove_punctuation(text):
    result = ""

    for ch in text:
        if ch not in string.punctuation:
            result += ch

    return result

s = input("Enter text: ")
print(remove_punctuation(s))