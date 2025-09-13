# 13 Adding Element in an Array
# Input: N = 5, array[] = {1,2,3,4,5}
# insertbeginning(6)
# insertending(7)
# insertatpos(8,4)
# Output: 6,1,2,8,3,4,5,7
num = list(map(int, input("enter a array : ").split(','))) # 1,2,3,4,5
num.insert(0, 6)
num.insert(3, 8)
print(num)

# 14 Find all repeating elements in an array
# Input: Arr[] = [1,1,2,3,4,4,5,2]
# Output:1,2,4
num = list(map(int, input("enter a array : ").split(','))) #1,1,2,3,4,4,5,2
emp=[]
repeat=[]
for i in num:
    if i not in emp:
        emp.append(i)
    else:
        if i in emp:
            repeat.append(i)
print("repeat elemnts in array : ", repeat)