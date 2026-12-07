# class Employee:
    
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#         self.company = "microsoft"
        
#     def calculate_bonus(self):
#         bonus = self.salary * 0.15 
#         return bonus
    
#     @classmethod
#     def update_company(cls, company):
#         cls.company = company
        
#     @classmethod # static method used as utility methods
#     def get_retirement_age():
#         print("retirement age is :", 60)      
        



################## inheritance & access modifiers #######################  
# #Base class
# class Animal:
#     def __init__(self):
#         self.__species = "mamal" # 
#         self._name = "animal"
#     def eat(self):
#         print("Animal is eating")


# #Derived class
# class Dog(Animal):
#     def bark(self):
#         print("dog is barking")
        
# dog = Dog()
# dog.eat()
# dog.bark()      
# print(dog._name) # _protected variables can be accessed
# #print(dog.__species) private member which cannot be accessed directly like this and gives :AttributeError: 'Dog' object has no attribute '__species'

# print(dog.__dict__) # to access private mem we cna use dict to get how private avriables are being declared
# # this gives {'_Animal__species': 'mamal', '_name': 'animal'}
# print(dog._Animal__species)

#Base class with constructor overloading
class Animal:
    def __init__(self, species):
        self.__species = species # 
        self._name = "animal"
    def eat(self):
        print("Animal is eating")


#Derived class
class Dog(Animal):
    def __init__(self, species):  # constroctuor overloading
        super().__init__(species)
    def bark(self):
        print("dog is barking")
        
dog = Dog()
dog.eat()
dog.bark()      
print(dog._name) # _protected variables can be accessed
#print(dog.__species) private member which cannot be accessed directly like this and gives :AttributeError: 'Dog' object has no attribute '__species'

print(dog.__dict__) # to access private mem we cna use dict to get how private avriables are being declared
# this gives {'_Animal__species': 'mamal', '_name': 'animal'}
print(dog._Animal__species)
                