
# 1. WAP to print sum of minimum digit and maximum odd digit in the given number.
# input: 2875
# output: 15(min even + Max odd)

# num=input("enter a number : ")
# minEven=float('inf')
# maxOdd=float('-inf')
# for i in num:
#     if int(i)%2==0:
#         if int(i)<minEven:
#             minEven=int(i)
#     else:
#         if int(i)>maxOdd:
#             maxOdd=int(i)
# print("min even", minEven)
# print("max odd ", maxOdd)
# print(minEven+maxOdd)   


# WAP to check whether vowel count is more or non-vowels count is more.

num=input('enter a string:')
vowels="aeiouAEIOU"
vowels_count=0
nonvowels_count=0
for i in num:
    if i in vowels:
        vowels_count=vowels_count+1
    else:
      nonvowels_count=nonvowels_count+1

if vowels_count>nonvowels_count:
   print("vowels coutr is more:", vowels_count)
else:
   print("non vowels coutr is more:", nonvowels_count)



# 3. WAP to print the given string by using for range loop and for in loop

# num=input("enter a number : ")
# for i in range(0, len(num)):
#     print(i, num[i])
