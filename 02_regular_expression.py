import re

# Counting DIGITS, LETTERS, SPECIAL CHARACTERS and SPACES in a string
def count_characters(string):
    digit = 0
    letetr = 0
    special = 0
    schar = []

    for i in string:
        if i.isdigit():
            digit += 1
        elif i.isalpha():
            letetr += 1
        else:
            special += 1
            schar.append(i)

    return digit, letetr, special, schar


string = "I have a black dog. Swarup is a good"

digit, letetr, special, schar = count_characters(string)
print("Digits:", digit)
print("Letters:", letetr)
print("Special Characters:", special)
print("Special Characters List:", schar)

print(len(re.sub(r"[^a-zA-Z]", "", string)))
print(len(re.sub(r"[^0-9]", "", string)))
print(len(re.sub(r"[ \s]", "", string)))

# Removing all WHITE SPACES from a string
def remove_white_spaces(s):
    return re.sub(r'[ \s]',"", string)
s = "I have a black dog. Swarup is a good"
print(remove_white_spaces(s))

str1 = "C O D E"

spaces = re.compile(r'\s+')
result = re.sub(spaces, "", str1)
print(result)

str2 = "".join(char for char in str1 if char != " ")
print(str2)

str3 = str1.replace(" ", "")
print(str3)

# Count each word from a given paragraph

# def word_count(paragraph):
#     count_word = {}
#     words = re.findall(r'\b\w+\b', paragraph)
#     for word in words:
#         word = word.lower()
#         if word in count_word:
#             count_word[word] += 1
#         else:
#             count_word[word] = 1

#     return count_word


def word_count(paragraph):
    count_word = {}

    # Remove punctuation if needed (optional)
    paragraph = (
        paragraph.replace(".", "").replace(",", "").replace("!", "").replace("?", "")
    )

    words = paragraph.split(' ')

    for word in words:
        word = word.lower()
        if word in count_word:
            count_word[word] += 1
        else:
            count_word[word] = 1

    return count_word


paragraph = "I have a black dog. Swarup is a good boy. Swarup like to eat mutton"
print(word_count(paragraph))

s = "What is right in your mind is right in your world"

s1 = s.split()
print(s1)
s1 = s1[::-1]
print(s1)

s1 = " ".join(s1)
print(s1)