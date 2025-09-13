# num=int(input("enter a number: "))
# if (num//2)*2==num:
#     print("even number", num)
# else:
#     print("odd number ", num)


#using ternary operater find numbers and alphabets and special letter 
num=input("enter a number :") 
result = ("alphebets" if (num>='A' and num<='Z' ) or (num>='a' and num<='z' ) 
else "numbers" if ( num>='0' and num<='9') 
else "special characters" )
print(result)