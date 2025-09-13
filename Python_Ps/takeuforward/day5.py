# Remove Duplicates in-place from Sorted Array
# Input: arr[1,1,2,2,2,3,3]
# Output: arr[1,2,3,_,_,_,_] 
num=list(map(str, input('enter a array :').split(","))) #1,1,2,2,2,3,3
print(num)
emp=[]
for i in num:
    if i not in emp:
        emp.append(i)  
num1=list(map(int, emp))  
print("sorted array : ",num1)
        
# Remove Duplicates From an Unsorted Array
# Example 1:
# Input: arr[]={2,3,1,9,3,1,3,9}
# Output:  {2,3,1,9}
num=list(map(str, input('enter a array :').split(","))) #2,3,1,9,3,1,3,9
print(num)
emp=[]
for i in num:
    if i not in emp:
        emp.append(i)
num1=list(map(int, emp))  
print("unsorted array : ",num1)
        