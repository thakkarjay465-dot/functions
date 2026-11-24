def square(number):
    return number ** 2 

def square2(number2):
    return number2 * number2

squares = square(10)
print(squares)

squares2 = square2(10)
print(squares2)


def square3(*args):
    return[x**2 for x in args]

result = square3(10, 10)
print(result)  