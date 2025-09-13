class Vehicle:
    def info(self):
        print("parent class constructor")
class car(Vehicle):
    def car_info(self, name, speed):
        self.name=name
        self.speed =speed
        print(f"Name : {name} and speed : {speed}")
class sports_car(car):
    def details(self, name, speed):
        super().info()# parent class show first
        print("this is a sports car with 100 mileage")
        print(f"Name : {name} and speed : {speed}")
obj1 =sports_car()
obj1.details("suzuki", 100)
obj1.car_info("audi", 300)
