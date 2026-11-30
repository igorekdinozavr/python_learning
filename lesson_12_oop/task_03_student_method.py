class Student:
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade
    def show_info(self):
        print(self.name)
        print(self.grade)
student1=Student('Igor', 3)
student2=Student('Alex', 5)
student1.show_info()
student2.show_info()
