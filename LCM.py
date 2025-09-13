nums=[int(i) for i in input("enter a number : ").split()]
print(nums)
def lcm(num1, num2):
    max1 = num1 if num1>num2 else num2
    while True:
        if max1%num1==0 and max1%num2==0:
            return max1
        max1+=1
res=nums[0]
for num in nums[1:]:
    res=lcm(res, num)
print(res)