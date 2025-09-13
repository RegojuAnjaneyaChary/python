# WAP to print the single digit formed by adding the digits in the  in the given numbers
# input: 101 89 78
# Output: 2 8 6
# n=[int(i) for i in input("enter a number : ").split()]
# def digitSum(num):
#     if num<10:
#         return num
#     total=0
#     while (num!=0):
#         total+=num%10
#         num//=10
#         return digitSum(total)
# result=[digitSum(i) for i in n]
# print(result)






# valid paranthesis "()"-true , "{}()"- true, "][]()" -false, "{]"-false
class Solution:
    def process(self, s: str):
        emp = []
        for ch in s:
            if ch == "(":
                emp.append(")")
            elif ch == "[":
                emp.append("]")
            elif ch == "{":
                emp.append("}")
            elif not emp or emp.pop() != ch:
                return False
        if len(emp) >= 1:
            return False
        else:
            return True

        



