# List of Comprehension(To create a list in single line)
arr = [1,2,3,4,5,6,7,8,9,10,12,13,14]

list1 = [i for i in arr if i % 2 == 0]
print(list1)

dict = {i: "Even" if i % 2 == 0 else "odd" for i in arr}
print(dict)
