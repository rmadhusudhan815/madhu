# Prime number program in Python

def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):  # Check divisors up to sqrt(n)
        if n % i == 0:
            return False
    return True

# Main program
limit = int(input("Enter a number: "))
print(f"Prime numbers up to {limit} are:")

for num in range(2, limit + 1):
    if is_prime(num):
        print(num, end=" ")
