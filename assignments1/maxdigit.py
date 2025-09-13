num=input("enter a number : ") #45673
min_num=num[0]
max_num=num[0]
for i in range(1, len(num)):
    if num[i]<min_num:
        min_num=num[i]
    if num[i]>max_num:
        max_num=num[i]
print(max_num)
print(min_num)