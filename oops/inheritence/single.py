class Vehicle:
    def __init__(self):
        print("parent class constructor")
    def Vehicle_info(self):
         print("vehicle class ")
class car(Vehicle):
    def __init__(self, name, speed):
        self.name=name
        self.speed= speed
        super().__init__()
    def car_info(self):
        print("f car name is {self.name} and speed is {self.speed}")
c1= car("BMW", 100)
c1.Vehicle_info()
