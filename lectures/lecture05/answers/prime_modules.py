import sys

def find_nth_prime(n):
    """Finds the first n prime numbers."""
    # Handle edge case where user asks for 0 or 1 primes.
    if n < 1:
        return []
    
    primes = [2]
    test = 3 # Start checking from the next odd number
    
    while len(primes) < n:
        is_prime = True
        for p in primes:
            # Optimization: if p^2 is bigger than the number we're testing,
            # then 'test' must be prime.
            if p * p > test:
                break
            # If 'test' is divisible by a known prime, it's not prime.
            if test % p == 0:
                is_prime = False
                break
        
        if is_prime:
            primes.append(test)
            
        test += 2 # Only check odd numbers for primality
        
    return primes

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python find_prime.py <number_of_primes>")
        sys.exit(1)
        
    try:
        # Correctly use sys.argv[1] for the user's input
        num_to_find = int(sys.argv[1])
        prime_list = find_nth_prime(num_to_find)
        print(f"The first {num_to_find} primes are:")
        print(prime_list)
    except ValueError:
        print("Error: Please provide a valid integer.")