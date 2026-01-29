class Food:
    def __init__(self, name):
        self.name = name

class Fruit(Food):
    def __init__(self, name, vitamin):
        Food.__init__(self,name)
        self.vitamin = vitamin
    def pr(self):
        print(f"Name: {self.name}")
        print(f"Vitamin: {self.vitamin}")

meva = Fruit("Olma", "C vitamini")

meva.pr()