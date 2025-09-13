# num=int(input())
# diigit=num
# for i in range(2, num//2+1):
#     if num%i==0:
#         print(" not a prime number")
# else:
#     print("prime number")


# num=int(input())
# if num%2==0:
#     print("even")
# else:
#     print('odd')


num=input("enter a number : ")
add=''
for i in num:
    if i=='0':
        add=add+'1'
    elif i=='1':
        add=add+"0"
    else:
        add=add+i
print(add)



