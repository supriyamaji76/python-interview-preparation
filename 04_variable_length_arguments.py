# Implemeting variable length arguments in python
def average(*t): # *t for tuple variable length
    return sum(t)/len(t)

result1 = average(23, 45, 67, 89)
result2 = average(23, 45, 67, 89, 90, 12, 34, 56)

print(f'{result1: .2f}')
print(f'{result2: .2f}')


# Average with variable length dictionary
def average_with_kwarg(**kwargs): # **kwargs for variable length dictionary
    values = list(kwargs.values())
    return sum(values)/len(values)

print(f'{average_with_kwarg(num1=23, num2=56, num3=45, num4=3, num5=7): .2f}')


# Average with variable length dictionary and tuple
def average_with_kwarg_and_tuple(*args, **kwargs):
    values = list(args) + list(kwargs.values())
    return sum(values)/len(values)

print(f'{average_with_kwarg_and_tuple(23, 45, 67, num1=23, num2=56, num3=45, num4=3, num5=7): .2f}')