# Find the smallest element in an array
# Example 1:
# Input: arr[] = {2,5,1,3,0};
# Output: 0
# Explanation: 0 is the smallest element in the array.
#num={2,5,1,3,0}
# Find the smallest element in an array
num=[int(i) for i in input("enter a numbers").split()]
print(num)
min_num=float('inf')
for i in num:
    if i<min_num:
        min_num=i
print("smallest number in array is ",min_num)

# Find the Largest element in an array
num=[int(i) for i in input("enter a numbers").split()]
print(num)
max_num=float('-inf')
for i in num:
    if i>max_num:
        max_num=i
print("largest number in array is ",max_num)