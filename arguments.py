# ! POSITIONAL ARGUMENT 

#  this is simple argument  we using it throughout our main.py file 


def introduce(name, age):

    print("My name is", name)
    print("My age is", age)

introduce("jay", 19)

# ! KEYWORD ARGUMENT 

def student(name, age, course, city, college):
    print("My name is", name)
    print("My age is", age)
    print("My course is", course)
    print("My city is", city)
    print("My college is", college)

student("Jay", 19, "AI and ML", "Deesa", "Gokul University")

# ! DEFAULT ARGUMENT

def greet(name="Guest"):
    print("Welcome", name)

greet()
greet("Jay")

# ? COMBINING ALL THE ARGUMENTS 

def student(name, age, city="ahmedabad"):
    print("My name is", name)
    print("My age is", age)
    print("My city is", city)

student("jay",19, "mumbai")
student("jay",19)