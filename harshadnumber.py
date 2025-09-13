num=input("enter a num : ")
add=0
for i in num:
    add=add+int(i)
if int(num)%add==0:
    print(num,"Harshad number")
else:
    print(num, "not a harshad number")



