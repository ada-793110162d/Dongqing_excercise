#!/usr/bin/env python3

import sys
def is_prime(n):
    """Checks if a number is prime. Returns True or False."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


# --- Main part of the script ---

if len(sys.argv) < 2:
    print("Usage: python prime.py <number>")
    print("This will find all prime numbers smaller than <number>")
    sys.exit(1)

try:
    n = int(sys.argv[1])
except ValueError:
    print("Error: Please provide a valid integer")
    sys.exit(1)

prime_num = []

for i in range(2, n):
    if is_prime(i):
        prime_num.append(i)

print(f"All prime numbers smaller than {n}:")
print(prime_num)

