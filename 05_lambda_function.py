# Addition using lambda function
sum = lambda a, b: a + b

print(sum(2, 3))
print((lambda a , b : a + b)(2, 7))

# Finding FACTORIAL using lambda function
fact = lambda x : 1 if x == 1 else x * fact(x-1)

print(fact(4))

def factorial(n):
    f = 1
    if n == 0 or n ==1:
        return 1
    for i in range(1, n + 1):
        f = f * i
        
    return f

print(factorial(5))