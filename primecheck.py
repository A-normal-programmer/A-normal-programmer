from math import sqrt
def primes(y):
    primes = [2, 3, 5]
    n = 3
    x = 6
    primes_smaller_or_equal_sqrt_x = [2]
    while n < y:
        if primes[len(primes_smaller_or_equal_sqrt_x)] <= sqrt(x):
            primes_smaller_or_equal_sqrt_x.append(primes[len(primes_smaller_or_equal_sqrt_x)])
        for i in primes_smaller_or_equal_sqrt_x:
            if x % i == 0:
                break
            else:
                if i == max(primes_smaller_or_equal_sqrt_x):
                    primes.append(x)
                    n += 1
        x += 1
    print(primes)