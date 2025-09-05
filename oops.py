class Car():
    def set_details(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def show_details(self):
        print(f'This car is a {self.year} {self.make} {self.model}')  
        
car1 = Car() 
car1.set_details("Toyota", "Corolla", 2020)
car1.show_details()



class Student:
    def set_details(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def show_details(self):
        print(f'This student is {self.name}, {self.age} years old and in grade {self.grade}')

student1 = Student()
student1.set_details("Alice", 14, 9)
student1.show_details()



class Car:
    def set_details(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def show_details(self):
        print(f'This car is a {self.year} {self.make} {self.model}')