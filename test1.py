# num=[int(i) for i in input("enter a number : ").split()] #5 15
# # for i in range(num[0], num[1]+1)
# primes=''
# # print(num)
# # print(num[0], num[1])
# for i in range(num[0], num[1]):
#     if i>1:
#         for j in range(2, i//2+1):
#             if i%j==0:
#                 print("not a prime number")
#                 break
#             else:
#                 primes+=str(i)
#                 print("prime numbers")
# if primes==" ":
#     print("range {}to{} are zero." .format(num[0],num[1]))
# else:
#     print(primes)
    





# num=[int(i) for i in input("enter a number : ").split()]
# primes=""
# for i in range(num[0], num[1]+1):
#     for j in range(2, (i//2)+1):
#         if i%j==0:
#             # print("not a prime number")
#             break
#     else:
#         #print(i)
#         if i>1:
#            primes+=str(i)+" "  
#  
# #print("prime numbers : ", primes.split())
# print('the range of prime numbers {} to {} are'.format(num[0], num[1]), primes)
    



# num = [int(i) for i in input("Enter two numbers : ").split()]
# primes = ""

# for i in range(num[0], num[1] + 1):
#     is_prime = True
#     for j in range(2, i // 2 + 1):
#         if i % j == 0:
#             is_prime = False
#             break
#     if is_prime and i > 1:
#         print(i)
#         primes += str(i) + " "

# print("Prime numbers:", primes)



        
    

    