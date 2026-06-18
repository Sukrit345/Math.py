import math 
try:
    n = float(input("Enter a number: "))
    print(round(math.cos(math.radians(n))))
    print(round(math.sin(math.radians(n))))
    print(round(math.tan(math.radians(n))))
except:
    print("Invalid input! Please enter a valid number.")