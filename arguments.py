# ! POSITIONAL ARGUMENT 

#  this is simple argument  we using it throughout our main.py file 


# def introduce(name, age):

#     print("My name is", name)
#     print("My age is", age)

# introduce("jay", 19)

# ! KEYWORD ARGUMENT 

# def student(name, age, course, city, college):
#     print("My name is", name)
#     print("My age is", age)
#     print("My course is", course)
#     print("My city is", city)
#     print("My college is", college)

# student("Jay", 19, "AI and ML", "Deesa", "Gokul University")

# ! DEFAULT ARGUMENT

# def greet(name="Guest"):
#     print("Welcome", name)

# greet()
# greet("Jay")

# ? COMBINING ALL THE ARGUMENTS 

# def student(name, age, city="ahmedabad"):
#     print("My name is", name)
#     print("My age is", age)
#     print("My city is", city)

# student("jay",19, "mumbai")
# student("jay",19)

# ! variable length argument
# * *args 
# todo : args accept multiple positional argument

def add(*args):
    print(args)

add(10, 10)

def student(name, *marks):
    print("student:", name)
    print("marks:", marks)

student("jay", 90,45,76,87)

#  todo **kwargs 
# kwargs acccept multiple keyword argument

def student_info(**kwargs):
    print(kwargs)

student_info(
    name="jay",
    age=19,
    course="AI and ML",
    city="ahmedabad",
    college="Gokul University"
)

def student2_info(**details):
    print("name:", details["name"])
    print("age:", details["age"])
    print("course:", details["course"])
    print("city:", details["city"])
    print("college:", details["college"])

student2_info(
    name="jay",
    age=19,
    course="AI and ML",
    city="ahmedabad",
    college="Gokul University"
)

# * *args and **kwargs combination

def student(name, *args, **kwargs):
    print("name:", name)
    print("args:", args)
    print("kwargs:", kwargs)

student("jay", 90,45,76,87, city="ahmedabad", college="Gokul University")