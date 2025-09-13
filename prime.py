# num=input("enter a number : ")
# count = 0
# primesum=0
# for digit in num:
#     num1 = int(digit)
#     for i in range(2, num1//2+1):
#         if num1%i==0:
#           count = 1
#           break
#     if count == 0:
#        primesum += num1
# print(primesum)  

#prime number range

num=int(input("enter a number: "))
primesum = 0
for num in range(2, num+1):
    num1=num
    for i in range(2, num1):
        if num1%i==0:
            # print("non prime")
            break
    else:
        print(num, end=" ")
        print()
        print(sum(num1))