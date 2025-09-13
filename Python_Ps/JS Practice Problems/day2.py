# 3 Create a function that takes a number as an argument, increments the number by +1 and returns the result.
# def fun(increment):
#     return increment+1
# x=int(input("enter a number : "))
# print('after increment the number is ', fun(x))  



# 4 Create a function that takes the age in years and returns the age in days.
def days(years):
    leapyears =(years//4)
    return years*365+leapyears
x=int(input("enter a year : "))
print(days(x),"days") 