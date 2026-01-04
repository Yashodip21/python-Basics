# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# print("My name is", name, "and I am", age, "years old")

# print(type(name))
# print(type(age))
# print(name.upper())

# num1= 10
# num2=5
# print(num1+num2)
# print(num2 // num1)  # this is called floor division i.e. the output is quotient without reminder i.e. discarding the numbers after decimal point
# print(num2 % num1)   # this is called modulus i.e. the reminder after division
# print(3 ** 2)  

# # Python supports BODMAS rule when multiple operators are in line

# print(5 * 4 + 1)          # first multilpication will be executed
# print(1 + 5 * 4)          # same as above first multilpication will be executed
# print(5 * (4 + 1) )       # first brackets then rest

# # == checks whether left hand side and right hand side is equal

# print(2 == 2)   # if LHS = RHS, output True else False
# print(2 == 1)   # Here LHS is not equal to RHS

# print(3!=2)

# num=4
# num+=1
# print(num)

# num=4
# num=+1
# print(num)
# # if one  is false result also false int & operator
# print(True and True)
# print(True and False)
# print(False and True)
# print(False and False)
# # example
# x = 5
# print(x > 4 and x > 6)
# # if one is true result also the true
# print(True or True)
# print(True or False)
# print(False or True)
# print(False or False)
# x = 5
# print(x > 4 or x > 6)
# print(abs(-10))

# # If else
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("My name is", name, "and I am eligible")
# else:
#     print("My name is", name, "and I am not eligible")


# # Type casting  i.e. converting string to int 

# a = '2'
# b = '3'
# print(a, type(a))
# print(b, type(b))
# print('Addition = ', a+b)   # because this is string + string, the output will be simple concatenation of the digits i.e. output will be 23 instead of 5

# print()                     # Leaves a blank space in output

# a = int(a)
# b = int(b)
# print(a, type(a))       # here you'll get output as int
# print(b, type(b))       # here you'll get output as int
# print('Addition = ', a+b)

# #  Note, anything that you write in input() is accepted as string, even if it is an integer. Try passing some integer as input and check its datatype.

# num = input('enter some integer  -  ')   # pass some number e.g. 2
# print(num)
# print(type(num))

# new =int(num)
# print(type(new))

# #  Carry addition of two user-inputted numbers

# num1 = input('Enter first number:  ')
# num2 = input('Enter second number:  ')
# print(num1 + num2)    # this will simply append the two numbers one after the other
# print(int(num1) + int(num2))   # this will actuall carry out the addition
# # ______________________________________________________________
# # TUPLE

# courses = ('ba', 'bcom', 'bsc')

# courses = ('ba', 'bcom', 'bsc', 'bsc', 'ba')
# print(courses)
# print(type(courses))
# print(courses[1])    # Index 1 = Position 2

# help(tuple)

# for item in courses:     
#   print(item)

# # Use enumerate() function to get index of element as well

# for id, item in enumerate(courses):    # enumerate() returns index along with main data. Hence you need two variables at the left (id, item). These names could be any. 
#   print(id, item)

# # simply use + to combine two tuples into one

# print(('a','b','c') + (1, 2, 3))

# # To convert list into a tuple
# num = [1, 2, 3, 4]
# new = tuple(num)

# print(num)
# print(new)

# company = {
#   "name": "Tesla",              # this is called dictionary iteam. This dictionary has 3 items. 
#   "founder": 'Elon Musk',
#   "established": 2003
# }
# print(company)
# print(type(company))
# # change in the dict
# company['name'] = 'TESLAA'
# print(company)
# # help(dict)
# print(company.get("founder"))

# print(company.keys())
# print(company.values())
# print(company.keys())
# print(company.values())
# company.pop("name")
# print(company)
# del company['name']
# print(company)

# new = dict({'name': 'Apple', 'year': 1975, 'founder': 'Steve Jobs and Steve Wozniak'})     # dict is special keyword, wrap your dictionary within dict() 

# print(new)
# # simple for loop
# for item in new:              # this loops over only keys
#   print(item, new[item])      # for each key, let's access its value with new[keyname]
#   for key in new.keys():
#     print(key)

# for item in new:              # this loops over only keys
#   print(item, new[item])      # for each key, let's access its value with new[keyname]
#   for value in new.values():
#     print(value)
# # ______________________________________________________________
# # SETS IN THE
# s = {10, 50, 20}
# print(s)
# print(type(s))

# s.add(25)
# print(s)
# s.remove(10)
# print(s)


#While loop
# while x is less than 5, keep printing
x = 1
while x < 5:        # syntaxt is similar to for or if loop. Starts with while, ends with :, indentation for the while-block
    print(x)
    x += 1          # means x = x + 1

class Employee:            # We are defining a class named Employee (class has to be in lowercase)
    name = "John"          # name and age are called attributes of the class 
    age = 26

emp = Employee()           # emp is an object of class
print(emp.name)    
print(emp.age)
print(type(emp))

class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
    def details(self):
        print("Employee Name: ",  self.name)
        print("Employee Age: ", self.age)
 

emp1 = Employee("John", 26)         # creating object named emp1  --> the arguments are passed to init() automatically, and emp1 automatically gets name and age properties as passed
emp2 = Employee("Jane", 24)         # creating object named emp2  --> here also the arguments are passed to inti() without explicit calling

emp1.details()
emp2.details()
