class employees:
    company_name = "capgemini"
    def details(self, name, id, city, salary):
        self.name=name
        self.id=id
        self.city=city
        self.salary=salary
    def show_details(self):
        print(self.name, self.id, self.city, self.salary, self.company_name)
emp1=employees()
emp2=employees()
emp3=employees()
emp4=employees()
emp1.details("Balaji",101,"hyderabad","30k")
emp2.details("Ram",102,"chennai","30k")
emp3.details("lakshman",103,"benguluru","30k")
emp4.details("sai",104,"delhi","30k")
emp1.show_details()
emp2.company_name="TCS"
emp2.show_details()
emp3.company_name="TCS"

emp3.show_details()
emp4.show_details()