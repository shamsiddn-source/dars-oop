class Animal:
    def __init__(self, n):
         self.ism = n
class Dog(Animal):
    def __init__(self, n, s):
        super().__init__(n)
        self.sound = s
    def pr(self):
        print(f"ism: {self.ism}")
        print(f"Ovoz: {self.sound}")
dog1 = Dog("Max", "woof")
dog1.pr()
