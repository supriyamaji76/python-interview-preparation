# Integer to Decimal Conversion
import decimal
integer = 10

decimal_value = decimal.Decimal(integer)
print(decimal_value)
print(type(decimal_value))

# Converting string of digits to decimal
string = "123456789"
decimal_value = decimal.Decimal(string)
print(decimal_value)
print(type(decimal_value))

# Reverse a string using extended slicing technique
def reverse_string(s):
    return s[::-1]

string = "Hello, World!"
reversed = reverse_string(string)
print(reversed)

# Counting vowels in a given word
def count_vowels(word):
    vowels = 'aeiouAEIOU'
    count = 0
    for character in word:
        if character in vowels:
            count+=1
    return count

s = "I have a black dog. Swarup is a good boy"
count = count_vowels(s)
print(count)


# Counting consonants in a given word
def count_consonant(word):
    vowels = "aeiouAEIOU"
    count = 0
    for character in word:
        if character not in vowels:
            count += 1
    return count

s = "I have a black dog. Swarup is a good boy"
count = count_consonant(s)
print(count)


# Counting the numbers of occurrences of a specific character in a string
def count_occurance(string, character):
    count = 0
    for char in string:
        if char == character:
            count+=1
    return count

string = 'Programming'
character = 'm'
print(count_occurance(string, character))


# Writing FIBONACCI series
# fib = [0, 1]
# n = 10

# for i in range(n-2):
#     fib.append(fib[-1] + fib[-2])


# print(', '.join(str(i) for i in fib))

def fibonacci(n):
    fibo = []
    a, b = 0, 1
    for _ in range(n):
        fibo.append(a)
        a, b = b, a + b
    return fibo
n = 10
print(', '.join(str(e) for e in fibonacci(n)))

# Writing a program to find the FACTORIAL of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

n = 5
print(factorial(n))

# Finding the LARGEST number in a list
def find_largest_number(numbers):
    largest = numbers[0]
    for i in range(1, len(numbers)):
        if numbers[i] > largest:
            largest = numbers[i]

    return largest

num = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(find_largest_number(num))


# Converting a list into a string
def list_to_string(array):
    # str_arr = ""
    # for i in range(len(array)):
    #     str_arr += array[i]
    return " ".join(array)
array = ['P', 'Y', 'T', 'H', 'O', 'N']

print(list_to_string(array))


# Check two strings are ANAGRAMS or not
def check_anagram(str1, str2):
    str1 = str1.replace(" ","").upper()
    str2 = str2.replace(" ", "").upper()
    
    if sorted(str1) == sorted(str2):
        return True
    else:
        return False
    
str1 = "listen"
str2 = "silent"
print("Anagram:", check_anagram(str1, str2))


# Checking if a string is PALINDROME using extended slicing technique
def check_palindrome(string):
    if string == string[::-1]:
        return True
    else:
        return False
    
print("Palindrome:", check_palindrome(string="AABAA"))