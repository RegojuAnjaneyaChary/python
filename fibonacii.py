# num=int(input("enter a number"))
# a=0
# b=1
# strNum=str(num)
# add=""
# while a<=num:
#     add=add+str(a)+" "
#     c=a+b
#     a=b
#     b=c

# print(add)
# if strNum in add:
#     print("True")
# else:
#     print("False")



num=[int(i) for i in input("enter a number").split()] # 10 8 20 13 6
maxNum=max(num)
# print(maxNum)
a=0
b=1
res=[]
sum=0
while a<=maxNum:
    c=a+b
    a=b
    b=c
    res.append(a)
print(res)
for j in num:
    if j in res:
        sum=sum+j
print("sum of fibanocii number is ", sum)






     
