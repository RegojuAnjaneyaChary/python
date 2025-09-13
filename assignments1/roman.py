roman=input('Enter a Roman number : ')
values={'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
prev=0
total=0
for i in range(len(roman)-1, -1, -1):
    value = values[roman[i]]
    if value < prev:
        total=total-value
    else:
        total=total+value
        prev=value       
print(total)