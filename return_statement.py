# ! RETURNING A VALUE 

def add(a,b):
    # print(a + b)
    return a + b

def subtraction(a,b):   
    return a - b

# * NOTE: in print we can only get an output printed but in return we can actually use it in another function

# add(10, 20)
result = add(50,10)
result2 = subtraction(20 ,10)

final_output = result * result2
print(result) 
print(result2)

print(final_output)

# ! RETURNING MULTIPLE VALUES

def calculate(a,b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    return addition, subtraction, multiplication, division

    
result = calculate(10, 20)
print(result)

def addition(*args):
    return sum(args)

result = addition(1,2,3,4,5)
print(result)  