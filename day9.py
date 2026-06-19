# # #Filter:
# # number=[1, 2, 3, 4, 5]
# # even = list(filter(lambda y: y %2 == 0,  number))
# # print(even)


# # #lambda
# # x = lambda a : a + 10
# # print(x(5))

# # x = lambda a, b: a * b
# # print(x(5, 6))

# add = lambda a, b: a + b
# print(add(10, 20))


# #find larger number:
# larger = lambda  a, b: a if a > b else b
# print(larger(10, 20))
# #Find largest of 3 numbers
# largest = lambda a, b, c: a if (a > b and a > c) else (b if b > c else c)

# print(largest(10, 25, 15))
# #Map
# numbers = [1, 2, 3, 4, 5]
# squared_numbers = list(map(lambda x: x ** 2, numbers))
# print(squared_numbers)

# def myfunc(n):
#     return len(n)
# x = myfunc(('apple', 'banana', 'cherry'))
# print(x)
    
# def fun(a, b):
#     return a + b
# x = map(fun, ('apple', 'banana', 'cherry'), ('orange', 'lemon', 'pineapple'))
# print(x)

# print(list(x))

# exceptionhandling
# try:
#     x="ali"
#     print(x)
# except:
#     print("An exception occurred :")

# try:
#   print(x)
# except ValueError:
#   print("Variable x is not defined")
# except:
#   print("Something else went wrong")   
# #you can use many except as you want 
# try:
#   print(y)
# except:
#   print("Hello world :")
# else:
#   print("raiu")   

# #else
# #you can use the else keyword to define block of code to be executed if no error were raised.
# #example;
# try:
#   print("Hello :")
# except:
#   print("Something went wrong:")
# else:
#   print("Nothing went wrong :")  

#finally
# try:
#     print(x)
# except:
#     print("Something went wrong :")
# finally:
#     print("The 'try except' is finished .")  

# #Exception Handling:

#     # lst=[1, 2, 4, 3, 5, 2]
#     # print(lst[1])
#     # print(lst[2])
#     # print(lst[60])
# #to solve this kind of problem
# try:
#  lst=[1, 2, 4, 3, 5, 2]
#  print(lst[1])
#  print(lst[2])
#  print(lst[31])
# except:
#  print("Some error occured :")
#  print("Done bye:")

 #FILEHANDLING

 #For Read.
# f = open("dai9.py", "r") # also can open with keyword
# with open("dai9.py", "r") as f: # also can open with keyword
#  #if folder doesnot same then we will paste complete path 
# # x = f.read(2) # for read all files.
#     print(f.read())
# print(x)
# x=f.readline() #in which show single line of our file 
# print(x)
# print(f.readlines()) #in which show  all lines of file in list [1line, 2line, 3line, 4line]

# f.close()
#Write mood
# with open("day.txt", "w") as f:
#         #   f.write("Hayat Rai") #this overwrite on this file
#        f.write("goodbye: \n")
#        f.write("hello \n")
#        f.write("learning python: \n")
# file_name = input("Enter  file name without extension.")
# file_name = file_name + ".txt"
# with open(file_name, "w") as f:
#     while True:
#         sentence = input("Enter your sentence  = ")
#         if sentence == 'q' or sentence == 'Q':
#             break
#         f.write(sentence + "\n" )

# with open("hey.txt", "a") as f:
#     f.write("A new line: ")
#Class
#Create a Class
#To create a class, use the keyword class:
# class MyClass:
#   x = 5
# p1 = MyClass()
# print(p1.x)
#for delettion use del object name
#del p1
#pass statement 
#class  definition could not be empty but if have you need any required for keep empty definition of class to use pass statment.
# class Person:
#    pass

# p2=Person()

#define init-method:
class person:
    def __init__(self, name, age):
       self.name =  name
       self.age = age
p1 = person("Ali", 20)
print(p1.name)
print(p1.age)       
#Without the __init__() method, you would need to set properties manually for each object:
class Person:
  pass

p1 = Person()
p1.name = "Ahmed."
p1.age = 25

print(p1.name)
print(p1.age)
#Multiple Parameters
class Person:
  def __init__(self, name, age, city, country):#method
    self.name = name #attribute.
    self.age = age #attribute.
    self.city = city #attribute.
    self.country = country #attribute.

p1 = Person("alyan", 20, "Lahore", "Pakistan.")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)
#Attribute = Variable inside a class or object that stores data.
#Method = Behavior (what an object does)
class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello,", self.name)

s1 = Student("Ali")
s1.greet()#method.

#str method
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

p1 = Person("ali", 20) 
print(p1)