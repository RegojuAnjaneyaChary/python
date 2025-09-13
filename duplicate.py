num=input('enter a number: ').split() # 10 20 40 30 10 30 
uni=[]
dup=[]
count_dict={}
for i in num:
    count_dict[i]=count_dict.get(i, 0)+1    #10 1st time 0 return 0+1 {1} 20 40 30 10 1+1{2} 30{2}
for i, count in count_dict.items():
    if count>1:
        dup.append(i)
    else:
        uni.append(i)
print("Duplicate Numbers:", dup)
print("Unique Numbers:", uni)

