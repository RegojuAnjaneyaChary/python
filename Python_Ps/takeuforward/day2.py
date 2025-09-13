# Find Second Smallest and Second Largest Element in an array
# num = [int(i) for i in input('enter a number : ').split()]
# # print(num)
# min_num=float('inf')
# min_num2=float('inf')
# max_num=float('-inf')
# max_num2=float('-inf')
# for i in num:
#     if i>max_num:
#         max_num2=max_num
#         max_num=i
#         # print("max number is : ", max_num)
#         # print("second max number is : ", max_num2)
#     elif i>max_num2 and i<max_num:
#         max_num2=i
#     if i<min_num:
#         min_num2=min_num
#         min_num=i
#     elif i<min_num2 and i>min_num:
#          min_num2=i
# print("second smallest number is : ", min_num2)
# print("second largest number is : ", max_num2)


# Reverse a given Array
num = [int(i) for i in input('enter a number : ').split()]
x=num[::-1]
print("revers array ", x)