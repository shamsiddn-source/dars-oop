class Person:
    def __init__(self, n, a):
        self.name = n
        self.age = a
class Student(Person):
    def __init__(self, n, a, g):
        super().__init__(n, a)
        self.grade = g
    def pr(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")
s1 = Student("Ali", 18, 56)
s1.pr()