class Worker:
    def __init__(self,f_n, s):
        self.full_name = f_n
        self.salary = s
class Programmer(Worker):
    def __init__(self, f_n, s,l):
        super().__init__(f_n, s)
        self.langue = l
    def pr(self):
        print(f"Full name: {self.full_name}")
        print(f"Salary: {self.salary}")
        print(f"language: {self.langue}")
lst= [
    Programmer("Salohiddin Qodirov", "700$ - 1000$", "HTML,CSS,JS"),
    Programmer("Shamsiddin Botirov", "700$ - 1300$", "C, PHTYON"),
    Programmer("Imon Nosirov", "650$ - 1200$", "PHP")
]
for i in lst:
    i.pr()