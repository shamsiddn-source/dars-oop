class Vehicle:
    def __init__(self, b, s):
        self.brand = b
        self.speed = s
class Bike(Vehicle):
    def __init__(self, b, s,v):
        super().__init__(b, s)
        self.vazn = v
    def pr(self):
        print(f"Brand: {self.brand}")
        print(f"Speed: {self.speed}")
        print(f"Vazn: {self.vazn}")
bikes = [
    Bike("Trek", "20km/h", "20kg"),
    Bike("Giant", "16km/h", "30kg"),
    Bike("Scott", "30km/h", "16kg"),
]
for i in bikes:
    i.pr()