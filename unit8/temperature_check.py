# temp = float(input("Enter a temperature in °C: "))
temps = [40, 30, -5]
from demo_package import classify_temperature

for temp in temps:
    print(classify_temperature(temp))