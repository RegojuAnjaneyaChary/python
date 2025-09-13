# dictionary methods

# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# print(marks)
# marks['python']=34
# print(marks)


#update method
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# marks.update({"python":56, "java":67})
# print(marks)

#delete method
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# del marks['M1']
# print(marks)

#pop method
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# marks.pop("M2")
# print(marks)

#popitems method 
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# marks.popitem()
# print(marks)  # delete last adding key and value


#fromkeys method
# sub={"phy", "M2", "chem", "M1"} #using fromkey same values added at a time 
# marks=dict.fromkeys(sub, 50)
# print(marks)


# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# marks.clear()
# print(marks)



#accessing elements
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# print(marks.get('chem'))

#setdefault
# marks={"phy":50, "M2":60, "chem":43,"M1":30}
# marks.setdefault("age",20)
# print(marks)