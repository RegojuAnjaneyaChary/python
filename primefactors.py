# num=int(input('enter a number : '))
# for i in range(2, num//2+1):
#     if num%i==0:
#         print("not  a prime ")
#         break
# else:
#     print("prime")

num=int(input('enter a number : '))
count=0
for i in range(1, num+1):
    if num%i==0:
        count+=1
if count==2:
    print("prime ")
else:
    print("non prime")