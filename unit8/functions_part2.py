def calculate():
    result = 10 + 20
    print(result)

# print(result) will result in name is not defined
def sum(a, b):
    return a + b

print(sum(5, 10))

# Multiple return values
def sum_and_diff(a, b):
    """Calculates the sum and difference of a and b"""
    sum_value = a + b
    difference = a - b
    return sum_value, difference

res1, res2 = sum_and_diff(10, 5)
print(res1, res2)