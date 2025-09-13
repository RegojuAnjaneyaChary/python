#Create a function that takes a name and returns a greeting in the form of a string. Don't use a normal function, use an arrow function.
# def fun(name):
#     return "hello" +" " + name
# str=input("enter a string : ")
# print(fun(str))

# 10 Create a function that takes an array of 10 numbers (between 0 and 9) and returns a string of those numbers formatted as a phone number 
# (e.g. (555) 555-5555).
def fun(num):
    return f"({num[0]}{num[1]}{num[2]}) {num[3]}{num[4]}{num[5]}-{num[6]}{num[7]}{num[8]}"
num=input("enter a number ")
print(fun(num))


