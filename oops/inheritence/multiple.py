class Vehicle:
    def info(self):
        print("parent class constructor")
class car:
    def car_info(self, name, speed):
        self.name=name
        self.speed =speed
        print(f"Name : {name} and speed : {speed}")
class sports_car(car, Vehicle):
    def details(self):
        super().info()# parent class show first
        print("this is a sports car with 100 mileage")
obj1 =sports_car()
obj1.details()
