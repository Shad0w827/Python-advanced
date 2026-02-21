# #Feautures of Object Orriented Programming
# # 1. Inheritance
# # 2. Polymorphism
# # 3. Encapsulation
# # 4. Data Abstraction

# #Inheritance
# # -> Sharing attributes and methods between a parent class and a child class.
# # -> Syntax: class ChildClass(ParentClass):

# class Person:
#     def __init__(self,name):
#         self.name = name

#         def greet(self):
#             print(f"Hello {self.name}")

# class Student(Person):
#     def __init__(self, name):
#         super(). __init__(name)

#     def greet(self):
#         print(f"Hi, I'm {self.name}")#Function overriding

# p = Person("Alice")
# s = Student("Bob")

# p.greet()
# s.greet()


# #2. Polymorphism
# # -> Objects of different classes being treated as objects of a parent class
# #-> Having multiple form of a same method

# class Person:
#     def show_details(self):
#         print("I am a person")

# class Student(Person):
#     def show_details(self):
#         print("I am a student")

# class Teacher(Person):
#     def show_details(self):
#         print("I am a teacher")

# people = [Student(),Teacher()]

# for person in people:
#     person.show_details()

# #Classwork
# class User:
#     def __init__(self,name):
#         self.name = name

#     def borrow_limit(self):
#         return 0
#     class Student(user):
#         def borrow_limit(self):
#             return 3
        
# class Teacher(User):
#     def borrow_limit(self):
#         return 5
    
# users = [Student("Paarth"),Teacher("Utsav")]
# for user in users:
#     print(f"{user.name}can borrow up to {user.borrow_limit()} books")