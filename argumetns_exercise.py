def calculate_sum(*args):
    total = 0 
    for i in args:
        total += i
    return total

print(calculate_sum(1,2,3,4,5))

def max_number(*args):
    max = args[0]
    for i in args:
        if i > max:
            max = i 
    return max

print(max_number(1,2,3,4,5))


def student_marks(name, *marks):
    print("name", name)
    print("marks", marks)
    
    avg_marks = sum(marks)/len(marks)
    print(avg_marks)
    return

student_marks("jay", 89, 78, 90, 65, 45)

def person_detail(**detail):
    for key, value in detail.items():
        print(key, value)

person_detail(name="jay", age=22, city="surat")

def product_detail(**products):
    print("product name: ", products["name"])
    print("product price: ", products["price"])
    print("product quantity: ", products["quantity"])
    print("product quality: ", products.get("quality"))

product_detail(name = "apple", price = 100, quantity = 10)
# print(product_detail.get("quality"))


def employee(name, *skills, **details):
    print("name", name)
    print("skills", skills)
    print("details", details)

employee("jay", "python", "git", "github", age=22, city="surat", salary=50000)

def calculator(operations, *numbers):
    if not numbers:
        return 0
    
    if operations == "addition":
        result = sum(numbers)
    elif operations == "subtrasction":
        result = numbers[0]
        for num in numbers[1:]:
            result -= num
    elif operations == "multiplication":
        result = 1 
        for num in numbers:
            result *= num
    elif operations == "division":
        result = numbers[0]
        for num in numbers[1:]:
            result /= num
    return result

print(calculator("addition", 1,2,3,4,5))
print(calculator("division", 1,2,3,4,5))