def primes(n):
    result = []

    for num in range(2, n+1):
        count = 0

        for i in range(2, num):
            if num % i == 0:
                count += 1

        if count == 0:
            result.append(num)

    return result

n = int(input("Enter limit: "))
print(primes(n))