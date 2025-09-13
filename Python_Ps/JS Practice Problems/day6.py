
# 13 Create a function that takes an array of numbers and returns the second largest number.
# Example:
# secondLargest([10, 40, 30, 20, 50]) ➞ 40
num = list(map(int, input("enter a array : ").split(', '))) #10, 40, 30, 20, 50
max_num=float('-inf')
secondLargest=float('-inf')
for i in range(0, len(num)):
    if num[i]>max_num:
        secondLargest=max_num
        max_num=num[i]
    else:
        if max_num<num[i] and num[i]>secondLargest:
            secondLargest=num[i]
print("second largest number : " ,secondLargest)


#14 Create a function that takes an array of items, removes all duplicate items and returns a new array in the same sequential order as the old array (minus duplicates).
# Example:
# removeDups([1, 0, 1, 0]) ➞ [1, 0]
# removeDups(["The", "big", "cat"]) ➞ ["The", "big", "cat"]
# num = list(map(str, input("enter a array : ").split(', '))) # The, big, cat, big    1, 0, 1, 0
# # print(num)
# dup=[]
# uni=[]
# for i in num:
#     if i not in uni:
#         uni.append(i)
#     else:
#         if i in uni:
#             dup.append(i)            
# print("duplicates are : ", dup)
