class Device :
    def __init__(self, b):
        self.brand = b
class Phone(Device):
    def __init__(self, b,r):
        super().__init__(b)
        self.ram = r
    def pr(self):
        print(f"Brand: {self.brand}")
        print(f"Ram: {self.ram}")
p = Phone("Apple", "A18")
p.pr()