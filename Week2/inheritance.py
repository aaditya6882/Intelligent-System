class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
class Car(Vehicle):
    def __init__(self, brand, speed, number_of_doors):
        super().__init__(brand, speed)
        self.number_of_doors = number_of_doors

    def display_info(self):
        print(f"Brand: {self.brand}, Speed: {self.speed} km/h, Number of Doors: {self.number_of_doors}")
class Bike(Vehicle):
    def __init__(self, brand, speed, has_gear):
        super().__init__(brand, speed)
        self.has_gear = has_gear

    def display_info(self):
        print(f"Brand: {self.brand}, Speed: {self.speed} km/h, Has Gear: {self.has_gear}")
if __name__ == "__main__":
    car = Car("Toyota", 180, 4)
    bike = Bike("Yamaha", 120, True)

    car.display_info()
    bike.display_info()