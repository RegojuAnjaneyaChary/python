# range in palindrome in while loop

# min=int(input("enter a min number "))
# max=int(input("enter a max number "))
# i=min
# while i<=max:
#     add=0
#     dup = i
#     while dup!=0:
#         rem=dup%10
#         dup=dup//10
#         add=add*10+rem
#         #print(add)
#     if (i==add):
#         print(i,"palindrome")
#     i+=1







# i=input("enter a number: ")
# add=0
# while i!=0:
#         rem=i%10
#         i=i//10
#         add=add*10+rem
#         print(add)




#range in palindrome in for loop
# min=int(input("enter a min number "))
# max=int(input("enter a max number "))

# for i in range(min, max+1):
#     a=i
#     add=0
#     while i!=0:
#         rem=i%10
#         i=i//10
#         add=add*10+rem
#         # print(add)
#     if a==add:
#         print(a, end=" ")
    




# i=int(input("enter a min number "))
# add=0
# while i!=0:
#     rem=i%10
#     i=i//10
#     add=add*10+rem
#     print(add)
    # if a==add:
    #     print(a)


# num=int(input("enter a number : "))
# i=num
# while i>=0:
#     print(i)
#     i-=1

  

#palindrome using string              i/p rotator

num=input("enter a string : ")
revstr=''
for i in range(len(num)-1, -1, -1):
    revstr=revstr+num[i]
print(revstr)
if num==revstr:
    print("palindrome")
else:
    print('not a palindrome')
    
