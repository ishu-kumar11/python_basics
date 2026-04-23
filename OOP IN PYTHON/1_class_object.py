#Lesson 1 : class, object, self, init

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def introduce(self):
#         print("My name is ", self.name)
        
# student1 = Student("Ishu", 19)
# student1.introduce()

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand
        
    def display(self):
        print(f"My car brand name is {self.brand} and my car color is {self.color}")

    def drive(self):
        print("Car is moving")

    def stop(self):
        print("Car stopped")
        
car1 = Car("Red", "BMV")
car1.display()
car1.drive()
car1.stop()
        