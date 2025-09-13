# 1) Level - Medium
# Problem: Given a string, calculate the sum of numbers in a string (multiple consecutive digits are considered one number)

# Examples:
# Example 1:
# Input: string = “123xyz”
# Output: 123

# Example 2:
# Input: string = “1xyz23”
# Output: 24






# 2) Level - Easy
# Problem Statement: Find all factors of a number or find all distinct divisors of a natural number.

# Examples:

# Example 1:
# Input: n = 6
# Output: 1,2,3,6
# Explanation: 6 is divisible by 1,2,3,6

# Example 2:
# Input: n = 9
# Output: 1,3,9
# Explanation: 9 is divisible by 1,3,9

num=int(input('enter a number'))
add=''
for i in range(1, num+1):
    if num%i==0:
        add=add+str(i)
x=" ".join(add)
print(x)