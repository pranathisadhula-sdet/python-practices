"""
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


class Student:
    college_name:str = "VIT" # class level variable similar to private static String collegeName in java, dont get confused with this as instance varaiable
    def __init__(this_instance, name): # initialiser. this_instance is self itself -- we can name self with any name like this_instance
        this_instance.name = name

    def add_marks(self, marks):
        self.marks = marks
    
    def display(this_instance): # instance method
        print(f"Helo {this_instance.name}")

stud = Student("Pranathi")
stud.display()
print(stud.__dict__)
print(stud.college_name) # this way of calling class variable is allowed but not recommended
print(Student.college_name) # always call your class variables using Class name
stud.add_marks(89)
print(stud.__dict__)





  