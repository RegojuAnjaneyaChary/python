# frequency of characters in a string  GeeksforGeeks
num = input("Enter a number: ")
frequency = {}
for char in num:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
print(frequency)