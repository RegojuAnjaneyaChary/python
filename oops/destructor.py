class Employee:
    company_name="Google"
    def __init__(self, name, skills):
        self.emp_name=name
        self.emp_skills=skills
    def emp_info(self):
        return f"Name: {self.emp_name} and skills:{self.emp_skills}"
    def __del__(self):
        print("object is deleted")

p1=Employee("rajesh", "[python, Javascript]")
print(p1.emp_info())
del p1.emp_skills  # del obj_skills.instance variable
p1.emp_skills=["java"] # deleted skills not showing after reassigning the value will show
print(p1.emp_skills)
print(p1.emp_info())

