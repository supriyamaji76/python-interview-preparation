# Create a generator that produced first n prime numbers
def isPrime(num):
    if num < 2:
        return False

    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False

    return True


def generatePrime(n):
    count = 0
    num = 2
    while count < n:
        if isPrime(num):
            yield num
            count += 1
        num += 1
        
            
# Example usage
n = 10
for prime in generatePrime(n):
    print(prime, end=" ")
