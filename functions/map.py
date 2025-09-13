# WAP to print the words without vowels in it in the given string by using filter

# input: Google Nano NTT Cyber Dxc
# output: NTT Dxc

# companies=input().split()
# print(companies)
# vowels="aeiouAEIOU"
# def NotVowels(comp):
#     for i in comp:
#         if i in vowels:
#             return False
#     return True
# vowComp=filter(NotVowels, companies)
# print(list(vowComp))


# WAP to convert all the words in the list to uppercase
# input: ab bc db
# output: AB BC DB

num=input("enter a string : ").split()
def cap(word):
    return word.upper()
nums=map(cap, num)
print(" ".join(list(nums)))