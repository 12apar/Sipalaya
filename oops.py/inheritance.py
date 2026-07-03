# class Person:
#     def __init__(self,name,age,gender):
#         self.name=name
#         self.age=age
#         self.gender=gender
        
#     def intro(self):
#         print(f"name is {self.name} and age is {self.age}")
        
# person1=Person(name='apar',age='12',gender='m')

# person2=Person(name='akite',age='33',gender='m')
# person1.intro()
# person2.intro()

# class Motorcycle:
#     def __init__(self,name,brand,milage):
#         self.name=name
#         self.brand=brand
#         self.milage=milage
#     def display(self):
#         print(f"the name is {self.name} and brand is {self.brand}")
        
# m1=Motorcycle('f1_hybrid','yamaha',280)
# m1.display()

# class Person:
#     def __init__(self,name,age,place):
#         self.name=name
#         self.age=age
#         self.place=place

# class Teacher(Person):
#     def __init__(self,name,age,place,position):
#         self.position=position
#         super().__init__(name,age,place)

# class Student(Person):
#     def __init__(self,name,age,place,class_room):
#         self.class_room=class_room
#         super().__init__(name,age,place)
#     def display(self):
#         print(f"name is {self.name} and class room is {self.class_room}")
        
# s=Student('apar',12,'sindhuli',121)
# s.display()


# class Living_things:
#     def __init__(self,name):
#         self.name=name


# class animal(Living_things):
#     def __init__(self,name,phylum):
#         self.phylum=phylum
#         super().__init__(name)
    
# class dog(animal):
#     def __init__(self,name,phylum,type):
#         self.type=type
#         super().__init__(name,phylum)
#     def dislplay(self):
#         print(f"the name is {self.name} and phylum is {self.phylum} and type is {self.type}")
        

# D1=dog('okey','vertebrate','pug')
# D1.dislplay()
    
