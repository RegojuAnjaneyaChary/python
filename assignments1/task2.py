# Problem Statement: Write a program to find a word in a given string that has the highest number of repeated letters. If not found, return -1.

# Examples:

# Example 1:
# Input: string=”abcdefghij google microsoft”
# Output: google
# Explanation: In “google” g appears 2 times, o appears 2 times which is highest among all words

# Example 2:
# Input: string = “cameron blue”
# Output: -1
# Explanation: No word has more than 1 letter.

# str1 = list(map(str, input("enter a string : ").split())) #abcdefghij google microsoft









# Problem Statement: Given a string, write a program to Capitalize the first and last character of each word of that string.

# Examples:

# Example 1:
# Input: String str = "take u forward is awesome"
# Output: “TakE U ForwarD IS AwesomE”
# Explanation: We get the result after capitalizing the first and last character of each word of a string

# Example 2:
# Input: String str = "Take u Forward is Awesome"
# Output: “TakE U ForwarD IS AwesomE”
# Explanation: Characters T, F, A are initially in uppercase , so they remain as they are in the result

# str = list(map(str, input("enter a string : ").split())) #Take u Forward is Awesome
# result=[]
# for i in str:
#     if len(i)==1:
#         result.append(i.upper())
#     else:
#        result.append(i[0].upper()+ i[1:-1]+i[-1:].upper())
# print(result)



x












# uni = []
# dup=[]
# for i in num1:
#     if i not in uni:
#         uni.append(i)
#         print(uni,"uniques")
#     else:
#         if i in uni:
#             dup.append(i)
# print(dup, dup.count(i), "duplicates")













# # print(num1)
# paircolors = 0
# for i in num1:
#     pairs = num1.count(i)//2
#     paircolors+=pairs
# print(paircolors)