class school:
    _name="XYZ"  #Protected
class student(school):
    def __init__(self, name, age, marks):
        super().__init__()
        self.name=name #public
        self.age=age #public
        self._marks =marks #protected
        #self._name = _name
    def details(self):
        print(f"Name : {self.name}, age:{self.age}, marks:{self._marks}and from the {self._name} school")
s1=student("john", 21, 80)
s1.details()
print(s1._marks)
print(s1._name)
