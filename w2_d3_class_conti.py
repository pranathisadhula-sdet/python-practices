class Employee:
    pass

emp1 = Employee()
emp2 = Employee()

emp1.name = "pran"
emp1.salary = "5000" ### ---> python allows to create or assign variables on the fly.

print(emp1.__dict__)

emp2.name = "pran"
emp2.salary = "5000"

print(emp2.__dict__)

print(emp1 == emp2) # --> returns false as the objects references are not equal


######## __init__ ##########
"""
most of the times init acts as constructor, but it also have other behaviours
"""
class Employees:
    """
    in java, new keyword + constrctor is used to create object
    where as, in python, __new__ acts as class creator and init acts as constructor
    """
    def __new__(cls): #--> creates class, uses cls as class level first argument, refering to the class itself. 
        print("creating the class Employees")
        return super().__new__(cls)
    
    def __init__(self): # for instance methods, fisrt argument is self
        print("initialising class ...")
