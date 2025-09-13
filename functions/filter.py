num=list(map(int, input().split())) #1 2 3 4 5 0
print(num)
maxprod=0
l1=[]
for i in range(0, len(num)-1):
    prod=num[i]
    for j in range(i+1, len(num)):
        prod=prod*num[j]
        maxprod=(max(prod, maxprod)) 
        # if maxprod == prod:
        #     l1.append(prod)
        #     print(l1)
print(maxprod)








# words=['banana', 'cherry', 'date', 'apple']
# filterwords=   filter(lambda word: len(word)>5, words) 
# print(list(filterwords))


# words=[1, 21, 33, 4, 5]
# filterwords=   map(lambda x: x*2, filter(lambda x:x % 2 == 0, words)) 
# print(list(filterwords))
