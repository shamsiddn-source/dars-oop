class Transport:
    def __init__(self, m, y):
        self.model = m
        self.year = y
class Car(Transport):
    def __init__(self, m, y, c):
        super().__init__(m, y)
        self.color = c
    def pr(self):
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Color: {self.color}")
car = Car("Malibu", 2020, "qora")
car.pr()   