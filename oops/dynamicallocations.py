
import types
class Vehicle:
    def __init__(self, name, speed):
          self.name=name
          self.speed=speed
    def details(self):
         print(f"Name : {self.name} speed : {self.speed}")

def milleage_details(self):
         print("Milleage is 100 ")
c1=Vehicle("BMW", 100)
c2=Vehicle("audi", 500)
c1.details()
c2.details()
c1.milleage_details = types.MethodType(milleage_details, c1)
c2.milleage_details() # not accessble the  milleage_details method
del c1.milleage_details # c1 obj deleted
c1.milleage_details() # after deleting c1 obj not accessible

