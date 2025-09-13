# Given an array of integers, rotating array of elements by k elements either left or right.
# Examples:
# Example 1:
# Input: N = 7, array[] = {1,2,3,4,5,6,7} , k=2 , right
# Output: 6 7 1 2 3 4 5
# Explanation: array is rotated to right by 2 position .
# Example 2:
# Input: N = 6, array[] = {3,7,8,9,10,11} , k=3 , left 
# Output: 9 10 11 3 7 8
# Explanation: Array is rotated to right by 3 position.

#right to left 
n, rot = list(map(int,input("enter : ").split()))
print(n)
print(rot) 
nums = input().split(",")
for i in range(1, rot+1):
    for j in range(len(nums)-1, -1, -1):
        if j==len(nums)-1:
            x=nums[j]
        else:
            nums[j+1] = nums[j]
    nums[0]=x
print(nums)
print(" ".join(nums))


#left to right
# n, rot = list(map(int,input("enter : ").split()))
# print(n)
# print(rot) 
# nums = input().split()
# for i in range(1, rot+1):
#     for j in range(0, len(nums)):
#         if j==0:
#             x=nums[j]
#         else:
#             nums[j-1]=nums[j]
#     nums[j]=x
# print(" ".join(nums))