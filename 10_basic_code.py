# Find the GCD of two numbers
def find_gcd(a, b):
    if a == 0 or a == b:
        return b
    elif b == 0:
        return a
    elif a > b:
        return find_gcd(a - b, b)
    else:
        return find_gcd(a, b - a)

num1 = 10
num2 = 20
print(f'GCD: {find_gcd(num1, num2)}')
print("--------------------------------------------------")

# 