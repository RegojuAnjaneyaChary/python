# Count frequency of each element in the array
# Example 1:
# Input: arr[] = {10,5,10,15,10,5};
# Output: 10  3
# 	 5  2
#         15  1
# Explanation: 10 occurs 3 times in the array
# 	      5 occurs 2 times in the array
#               15 occurs 1 time in the 

num = list(map(int, input("enter").split(',')))
num1=list(set(num))
for i in num1:
        print(i, num.count(i))
          
    



# Rearrange array in increasing-decreasing order
# Input: 4 2 8 6 15 5 9 20
# Output: 2 4 5 6 20 15 9 8
# num = list(map(int, input("enter").split()))
# num.sort()
# mid=len(num)//2
# res=num[0:mid]+num[mid:len(num)][::-1]
# res= [str(i) for i in res] 
# res1=' '.join(res)
# print(res1)