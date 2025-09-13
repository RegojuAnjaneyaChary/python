# input : 10 20 20 10 10 30 50 10 20
# output: 
# 10-4
# 20-3
# 50-1
# 30-1


# num1 = list(map(int, input("enter a number : ").split())) # 10 20 20 10 10 30 50 10 20
# num2 = list(set(num1))
# print(num2)
# for i in num2:
#     print("{}-{}".format(i,num1.count(i)))



# Sample Input
#              9
#              10 20 20 10 10 30 50 10 20
# Sample Output
#              3

# num = int(input("enter a number"))

num1 = list(map(int, input("enter a number : ").split())) # 10 20 20 10 10 30 50 10 20
num2 = list(set(num1))
pairs = 0
#print(num2)
for i in num2:
    pairs= pairs+(num1.count(i)//2)
    #print("{}-{}".format(i,num1.count(i)))
print("pairs count : ",pairs)