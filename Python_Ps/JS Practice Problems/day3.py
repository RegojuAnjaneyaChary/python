# sniCreate a function that takes voltage and current and returns the calculated power.

def function(vol, current):
    pow = vol*current
    return pow
v=int(input("enter a voltage value : "))
I=int(input("enter a current value : "))
print(function(v, I), "watts")


# Write a function that returns the string "something" joined with a space " " and the given argument a.
def str(n):
    return "something" + " " + n
a=input( "enter a string : ")
print(str(a))
    
