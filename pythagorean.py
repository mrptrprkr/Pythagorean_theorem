import math

# Pythagoras: c² = a² + b²

# Input the two shorter sides
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))

# Calculate the hypotenuse
c = math.sqrt(a**2 + b**2)

print(f"The hypotenuse is as follows: {c}")
