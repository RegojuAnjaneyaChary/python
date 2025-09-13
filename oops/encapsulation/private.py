class company:
    def details(self, project, cmp_name, budjet):
        self.cmp_name1 = cmp_name #public
        self.project=project #public
        self.__budjet = budjet#private
    def budjet_details(self):
        print(self.__budjet)
class Employee(company):
    def __init__(self, name, salary):
        self.name = name #public
        self.__salary = salary 
        def salary_details(self):
            print(self, __salary)
    def working(self):
        print(f"employee is working for (self.project)")
e1=Employee("raghu", 50000)
print(e1.name)
e1.details("NLP", "Wipro", "1M")
print(e1.project)
e1.working()
e1.budjet_details()
print(e1.cmp_name1)
#print(e1.__budjet)   
    #in private method wiil call only in class