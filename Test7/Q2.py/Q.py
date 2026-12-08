#2. Write a Python program that takes a list of strings as input and
#returns a new list containing the uppercase versions of the strings
#using list comprehension.

words = []
n = int(input("Enter number of strings: "))
for i in range(n):
    name = input("Enter string: ")
    words.append(name)
result = [i.upper() for i in words]

print("Original List:", words)
print("Uppercase List:", result)
