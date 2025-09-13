# Average of all the elements in the array
# Example 1:
# Input: N = 5, array[] = {1,2,3,4,5}
# Output: 3
# Explanation: Average is the sum of all the elements divided by number of elements.Therefore (1+2+3+4+5)/5 = 3.

num=list(map(int, input("enter a number ").split())) # 1 2 3 4 5 6 7
n=len(num)
n1=sum(num)
average=n1//n
print('Average is : ',average)


# Find Median of the given Array
# Example 1:
# Input: [2,4,1,3,5] 2,5,1,7=3.5
# Output: 3
num=list(map(int, input("enter a number ").split(","))) #2,4,1,3,5
num.sort()
length=len(num)
mid=length//2
if length%2==0:
    median=(num[mid-1]+num[mid])/2
else:
    median=num[mid]
print('median ', median)
