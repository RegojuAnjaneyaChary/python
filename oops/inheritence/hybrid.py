class Vehicle:
    def info(self):
        print("parent class constructor")

class car(Vehicle):
    def car_info(self, name, speed):
        super().info()# parent class show first
        self.name=name
        self.speed =speed
        print(f"Name : {name} and speed : {speed}")

class van(Vehicle):
    def van_details(self, name, speed):
        print("this is a van")
        print(f"Name : {name} and speed : {speed}")

class ecos(car, van):
    def ecos_details(self, name, speed):
        print("this is ecos")
        print(f"Name : {name} and speed : {speed}")

obj1 = ecos()
obj1.info()
obj1.car_info("ram", 200)

v1=van()
v1.van_details("rakesh", 100)
v1.info()
#v1.ecos() error parent not accessing the child proprties.