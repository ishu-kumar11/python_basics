#Lesson: 3 Inheritance, parent-child relationship

class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)
        
class Student(Person):
    def study(self):
        print(self.name, "is studying")
        
        
s = Student("Ishu")

s.show_name()   # from Person
s.study()       # from Student