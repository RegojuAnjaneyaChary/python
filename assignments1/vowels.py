# WAP to check whether vowel count is more or non-vowels count is more.

# input: Enter a string: Programming
# Output: Non-vowels

# num=input('enter a string:')
# vowels="aeiouAEIOU"
# vowels_count=0
# nonvowels_count=0
# for i in num:
#     if i in vowels:
#         vowels_count=vowels_count+1
#     else:
#       nonvowels_count=nonvowels_count+1

# if vowels_count>nonvowels_count:
#    print("vowels coutr is more:", vowels_count)
# else:
#    print("non vowels coutr is more:", nonvowels_count)



# WAP to print the given string by using for range loop and for in loop:

# input: Enter a string: Hello
# Output: H e l l o
# Output: H-0,e-1,l-2,l-3,o-4.

# num=input("enter a string: ")
# for i in range(0, len(num)):
#     print(f"{num[i]}-{i}",end=" ")
   


# non vowels finding 
# num=input("enter a string : ") #hello world 
# vowels="aeiouAEIOU"
# non_vowels=""
# for i in num:
#        if i not in vowels:
#              non_vowels=non_vowels+i
# print("nonvowels", non_vowels) #o/p  hll wrld

num=[2, 9, 4,  8, 1]
#num=[int(i) for i in input('enter a number: ').split()] # 2 9 4 8 1 max value
max_num=float("-inf")
max_num2=float("-inf")
for i in num:
      #  print(i)
   if i>max_num:
       max_num=i
      # print(max_num)
print(max_num)
for j in num:
   if j<max_num and j>max_num2:
          max_num2=j
print(max_num2) # 2nd max value
                
       
      
       
   
         
