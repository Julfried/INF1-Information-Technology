# Integrated functions
my_list = ["test", "test1"]
print(my_list)
len(my_list)

# Define your own functions
def greet1(name):
    text = f"Hello {name}!"
    print(text)

greet1("Anna")
greet1("Max")

# Define your own functions
def greet2(name, email):
    text = f"Hello {name} - {email}!"
    print(text)

greet2("Anna", "anna@gmail.com")
greet2("Max", "max@gmail.com")

# More complicated functions with default values
def repeat(message, num_times=10):
    for i in range(num_times):
        print(message)


message = "Alert, there is an fire alarm!"
repeat(message)
print()
repeat(message, 3)