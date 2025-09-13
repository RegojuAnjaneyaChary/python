
# in nested list greatest number finding
num=[[1,2,3], [3, 2, 4], [1, 2, 1],[10,30]]
maxsum=float("-inf")
for i in num:
    if sum(i)>maxsum:
        maxsum=sum(i)
        l1=i
print(l1)

    



# greatest number in numbers
# num1=10
# num2=15
# num3=6
# if num1>=num2 and num1>=num3:

#     print("greatest number: ", num1)
# elif num2>=num1 and num2>=num3   :
#     print("greatest number: ", num2)
# else:
#     print(num3)


#maxodd and mineven
# num=input("enter a number : ")
# max_odd=float('-inf')
# min_even=float('inf')

# for i in num:
#     if int(i)%2==0:
#         # print("even")
#         if int(i)<min_even:
#             min_even=int(i)
#             print(min_even,'min')
#     else:
#         # print("odd")
#         if int(i)>max_odd:
#             max_odd=int(i)
# print(max_odd, "max")







