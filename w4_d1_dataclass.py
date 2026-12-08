"""# class Student:

#     college_name:str = "VIT"

#     def __init__(self, name):
#         self.name =  name   

#     def add_marks(self, marks):
#         self.marks = marks

#     def display(self):
#         print(f"Hello {self.name}. Your marks is : {self.marks}")

# student1 = Student("Gaurav")
# student1.add_marks(50)
# student1.display()

# print(student1.college_name)

# student2 = Student("Vishal")

# print(Student.college_name)

# name, department, salary

# class Employee{

#     //instance variables
#     private String name;
#     private String department;
#     private float salary;

#     public static String collegeName;

#     public Employee(){

#     }

#     public Employee(String name, String department, float salary){
#         this.name = name;
#         this.department = department;
#         this.salary = salary;
#     }

#     public displayStudent(){
#         System.out.println("student name is : ", this.name)
#     }
# }

# class Student:

#     def __init__(self, name, department, salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display_student(self):
#         print(self.name)
#         print(self.department)
#         print(self.salary)



# student = Student()
# student.display_student()

# class Employee:
#     pass

# emp1 = Employee()
# emp2 = Employee()

# emp1.name = "gaurav"
# emp1.salary = 50000

# print(emp1.__dict__)

# emp2.name = "gaurav"
# emp2.salary = 50000

# print(emp1 == emp2)


# class Employee:

#     company = "Oracle India Private Limited"

#     #for class level methods first argument is cls, referring to the class itself.
#     def __new__(cls, *args, **kwargs):
#         print("Creating class Employee")
#         return super().__new__(cls)


#     #for instance methods first argument is self
#     def __init__(self, name, salary):
#         print("Initializing class...")
#         self.name = name
#         self.salary = salary
#         self.company = "microsoft"

#     def calculate_bonus(self):
#         bonus = self.salary * 0.15
#         return bonus

#     @classmethod
#     def update_company(cls, company):
#         cls.company = company

#     @staticmethod
#     def get_retirement_age():
#         print("retirement age is : ", 60)

# emp1 = Employee("gaurav", 50000)

# #access class level variable with Class name
# print(Employee.update_company("lloyds bank"))

# #accessing instance variable with the same name using instance
# print(emp1.company)
# print(Employee.company)
# Employee.get_retirement_age()

# print(emp1.calculate_bonus())

###################################### Inheritance ######################################

# Base class
# class Animal:

#     def __init__(self, species):
#         self.__species = species
#         self._name = "animal"

#     def eat(self):
#         print("Animal is eating")

#     def sound(self):
#         print("animal makes a sound")


# # Derived class
# class Dog(Animal):

#     def __init__(self, species):
#         super().__init__(species)

#     def bark(self):
#         print("Dog is barking")

#     def sound(self):
#         print("Dog barks")


# dog = Dog("mammal")
# dog.eat()
# dog.sound()
# print(dog._name)
# print(dog.__dict__)
# print(dog._Animal__species)

###################################### Multiple Inheritance ######################################

# class Camera:

#     def take_photo(self):
#         print("Taking photo")

#     def repair_device(self):
#         print("Repairing device: camera")

# class Phone:

#     def make_call(self):
#         print("Making call")

#     def repair_device(self):
#         print("Repairing device: phone")


# class SmartPhone(Camera, Phone):

#     def access_internet(self):
#         print("Accessing Internet")

# mobile = SmartPhone()
# mobile.take_photo()
# mobile.make_call()
# mobile.access_internet()
# mobile.repair_device()      # MRO - Method Resolution Order
# print(SmartPhone.mro())

###################################### Getters and Setters ######################################

# class Employee:

#     company = "Oracle India Private Limited"

#     #for class level methods first argument is cls, referring to the class itself.
#     def __new__(cls, *args, **kwargs):
#         print("Creating class Employee")
#         return super().__new__(cls)


#     #for instance methods first argument is self
#     def __init__(self, name, salary):
#         print("Initializing class...")
#         self.__name = name
#         self.__salary = salary
#         self.__company = "microsoft"

#     @property   #getter method
#     def salary(self):
#         return self.__salary


#     @salary.setter
#     def salary(self, value):
#         if value <= 0 :
#             raise ValueError("Salary must be more than 0")
#         self.__salary = value


#     def calculate_bonus(self):
#         bonus = self.salary * 0.15
#         return bonus

#     @classmethod
#     def update_company(cls, company):
#         cls.company = company

#     @staticmethod
#     def get_retirement_age():
#         print("retirement age is : ", 60)


# emp = Employee("gaurav", 50000)
# emp.salary = 60000
# print(emp.salary)

###################################### Operator Overloading ######################################

# class Digits:
#     def __init__(self, value):
#         self.value = value

# class Number:

#     def __init__(self, value):
#         self.value = value


#     def __add__(self, other):
#         sum = self.value + other.value
#         return Number(sum)

#     def __sub__(self, other):
#         sub = self.value - other.value
#         return Number(sub)

#     #use __str__ for users, equivalent of toString() of java
#     def __str__(self):
#         return f"number value stored is : {self.value}"

#     # use __repr__ for developers
#     def __repr__(self):
#         return f"Number overloads sub and add so we can use it with regular addition and subtraction"


#     def __eq__(self, other):
#         if not isinstance(other, Number):
#             return NotImplemented

#         return self.value == other.value


# number1 = Number(30)
# number2 = Number(30)

# result = number1 + number2

# print(result.value)


# result = number1 - number2

# print(result.value)

# print(number1)

# print(number1 == number2)

# digit = Digits(30)
# print(number1 == digit)"""

from dataclasses import dataclass, field

@dataclass
class Student:
    name:str
    age: int
    marks : float = 95.5 # default value
    #subjects : list = [] this creates shared list among all instances and this raises bugs, to valid, use below
    subjects : list = field(default_factory = list) # doesnt allow to create mutable objects which gets shared with multiple objects
    
    def is_passed(self):
        return self.marks > 30
    
    def grade(self):
        if self.marks >= 90 :
            return 'A'
        elif self.marks >=60:
            return 'B'
        return 'C'
    
    
stud1 = Student('pranathi', 37, 95.5)
stud1.subjects = ['math', 'physics']
print(stud1)    

stud2 = Student('pranathi', 37)
stud2.subjects = ['math', 'physics']
print(stud2)    

print(stud2 == stud1) # no need to explictly override eq opertaot, as its available in @dataclass