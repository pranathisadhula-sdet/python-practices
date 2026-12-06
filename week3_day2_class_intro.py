"""


# class Student:
   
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


class is blueprint with objects and their properties
"""
# class Student:
#     def display():
#         print("Helo Student")

# stud = Student()
# stud.display()      ===>  this throws error TypeError: display() takes 0 positional arguments but 1 was given as python is expecting to have self(any param) as param in display 

# class Student:
#     def display(this_instance):
#         print("Helo Student")

# stud = Student()
# stud.display() ==> this prints "Helo Student"


# class Student:
#     college_name:str = "VIT" # class level variable similar to private static String collegeName in java, dont get confused with this as instance varaiable
#     def __init__(this_instance, name): # initialiser. this_instance is self itself -- we can name self with any name like this_instance
#         this_instance.name = name

#     def add_marks(self, marks):
#         self.marks = marks
    
#     def display(this_instance): # instance method
#         print(f"Helo {this_instance.name}")

# stud = Student("Pranathi")
# stud.display()
# print(stud.__dict__)
# print(stud.college_name) # this way of calling class variable is allowed but not recommended
# print(Student.college_name) # always call your class variables using Class name
# stud.add_marks(89)
# print(stud.__dict__)




class Employee:
    # def __new__(cls): this expects params sent in init method
    #     return super().__new__(cls)
    
    def __new__(cls, name, salary): # new is always an optional, not a mandatory to use as there is no practical purpose to use
        return super().__new__(cls)
    
    def __init__(self, name, salary):
        print("employee instance init")
        self.name = name
        self.salary = salary
        
    def display(self):
        print(self.name)
        print(self.salary)
        
emp1 = Employee( "pranathi", 5000) 
emp1.display()

emp1.name = "sp"
emp1.salary = 6000
emp1.display()
print(emp1.__dict__)
           
    
        
  