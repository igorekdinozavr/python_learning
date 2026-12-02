class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class University:
    def __init__(self):
        self.students=[]
    def add_student(self, student):
        self.students.append(student)
    def show_student(self):
        for student in self.students:   
            print(student.name)
            print(student.age)
university=University()
Alex=Student('Alex', 19)
John=Student('John', 18)
Maria=Student('Maria', 20)
university.add_student(Alex)
university.add_student(John)
university.add_student(Maria)
university.show_student()
