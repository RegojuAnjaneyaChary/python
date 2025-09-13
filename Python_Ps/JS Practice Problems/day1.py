# # 1,Create a function that takes two numbers as arguments and returns their sum.
# def fun(n1, n2):
#     return n1+n2
# num1=int(input("enter a number : "))
# num2=int(input("enter a number : "))
# print(fun(num1, num2))

# 2,Write a function that takes an integer minutes and converts it to seconds.
# def fun1(min):
#    return min*60
# n1=int(input("enter a minutes : "))
# print(fun1(n1),"sec")




# 1) 
# Problem Statement: Given a string s, reverse the words of the string.
# Examples:
# Example 1:
# Input: s=”this is an amazing program”
# Output: “program amazing an is this”

str=input("enter a string : ").split()
str1=str[::-1]
str2=' '.join(str1)
print(str2)







# Problem: Given a String, find the largest word in the string.
# Examples:
# Example 1:
# Input: string s=”Google Doc”
# Output: “Google”
# str=input("enter a string : ").split()
# # print(str)
# emp=''
# max_length=0
# for i in str:
#     if len(i)>max_length :
#         max_length=len(i)
#         emp=i
#     elif len(i)==max_length:
#             emp+=" "+i

# print(max_length)
# print(emp)
