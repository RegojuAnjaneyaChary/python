class Vehicle:
    def info(self):
        print("parent class constructor")

class car(Vehicle):
    def car_info(self, name, speed):
        super().info()# parent class show first
        self.name=name
        self.speed =speed
        print(f"Name : {name} and speed : {speed}")

class sports_car(Vehicle):
    def details(self, name, speed):
        print("this is a sports car with 100 mileage")
        print(f"Name : {name} and speed : {speed}")

obj1 =sports_car()
obj1.details("suzuki", 100)
obj1.info()
