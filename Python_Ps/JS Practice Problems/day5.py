# Create a function that returns an array of strings sorted by length in ascending order.
# Example:
# sortByLength(["a", "ccc", "dddd", "bb"]) ➞ ["a", "bb", "ccc", "dddd"]
# num=list(map(str, input('enter a array :').split(","))) # a,ccc,dddd,bb
# num.sort()
# print(num)



# Create a function that takes an array of arrays with numbers. Return a new (single) array with the largest numbers of each.
# Example:
# findLargestNums([[4, 2, 7, 1], [20, 70, 40, 90], [1, 2, 0]]) ➞ [7, 90, 2]

num=[[4, 2, 7, 1], [20, 70, 40, 90], [1, 2, 0]]
largest_num=[]
for i in range(0, len(num)):
    max_num = max(num[i])
    largest_num.append(max_num)
print(largest_num