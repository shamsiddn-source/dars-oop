class Building:
    def __init__(self, a):
        self.address = a

class School(Building):
    def __init__(self, a, s_c):
        super().__init__(a)
        self.student_count = s_c
    
    def pr(self):
        print(f"Address: {self.address}")
        print(f"Student Count: {self.student_count}")

school1 = School("Toshkent viloyati Chinoz tumani", 450)
school1.pr()