class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class University:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_student(self):
        for student in self.students:
            print(student.name)
            print(student.age)

    def find_student(self,name):
        for student in self.students:
            if student.name == name:
                print(student.name)
                print(student.age)
                return
        print('Студент не найден')
    def remove_student(self,name):
        for student in self.students:
            if student.name == name:
                self.students.remove(student)
                print('Студент удален')
                return
        print('Студент не найден')


university = University()

Alex = Student('Alex', 19)
John = Student('John', 18)
Maria = Student('Maria', 20)

university.add_student(Alex)
university.add_student(John)
university.add_student(Maria)
university.remove_student('John')
university.find_student('John')
university.show_student()
university.remove_student('Daniel')
