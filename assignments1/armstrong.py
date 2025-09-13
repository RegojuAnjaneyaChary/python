num=int(input())
temp=num
n=len(str(num))
print(n)
sum=0
while temp>0:
    digit=temp%10
    sum=sum+digit**n
    temp=temp//10
    print(sum)
if sum==num:
    print("armstrong number")
else:
     print("not a armstrong number")  