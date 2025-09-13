# 1) Program to check if a string contains any special character
# Given a string, the task is to check if that string contains any special character (defined special character set). 
# If any special character is found, don’t accept that string.
# Examples : 
# Input: Geeks$For$Geeks
# Output: String is not accepted.
# Input: Geeks For Geeks
# Output: String is accepted

# str1= input("enter a string : ")
# specialChar ="!@#$%^&*()" 
# for i in specialChar:
#     if i in str1:
#         print("String is not accepted")
#         break
# else:
#     if i not in str1:
#         print("String is accepted")


# 2) Python – Swap commas and dots in a String

# Input: 14, 625, 498.002
# output: 14. 625. 498,002

# str1 = input("enter a string ")
# str2=str1.replace(".", "$") # $ taking for temporary
# str3= str2.replace(",", ".")
# str4= str3.replace("$", ",")
# print(str4)


# count checking
str1 = input("enter").split()
l1=[]
for i in str1:
    if str1.count(i)==1:
       # print(i, end="")
        l1.append(i)
        print(' '.join(l1))





