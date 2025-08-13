# Weather Modeling using Quadratic Solution
import math
# Stage 1: Hard-coded variables
print("Stage 1: Hard-coded variables")
a, b, c = 1, -3, 2  
D = b**2 - 4*a*c
if D >= 0:
    root1 = (-b + math.sqrt(D)) / (2*a)
    root2 = (-b - math.sqrt(D)) / (2*a)
    print(f"Roots: {root1:.2f}, {root2:.2f}")
else:
    real = -b / (2*a)
    imag = math.sqrt(-D) / (2*a)
    print(f"Complex Roots: {real:.2f} + {imag:.2f}i, {real:.2f} - {imag:.2f}i")

# Stage 2: Keyboard input
print("\nStage 2: Keyboard input")
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

D = b**2 - 4*a*c
if D >= 0:
    root1 = (-b + math.sqrt(D)) / (2*a)
    root2 = (-b - math.sqrt(D)) / (2*a)
    print(f"Roots: {root1:.2f}, {root2:.2f}")
else:
    real = -b / (2*a)
    imag = math.sqrt(-D) / (2*a)
    print(f"Complex Roots: {real:.2f} + {imag:.2f}i, {real:.2f} - {imag:.2f}i")

# Stage 3: Read from file (single set)
'''File: weather_coeffs.txt
Example content: 1 -3 2'''

print("\nStage 3: Read from file (single set)")
with open('weather_coeffs.txt', 'r') as f:
    a, b, c = map(float, f.readline().strip().split())

D = b**2 - 4*a*c
if D >= 0:
    root1 = (-b + math.sqrt(D)) / (2*a)
    root2 = (-b - math.sqrt(D)) / (2*a)
    print(f"Roots: {root1:.2f}, {root2:.2f}")
else:
    real = -b / (2*a)
    imag = math.sqrt(-D) / (2*a)
    print(f"Complex Roots: {real:.2f} + {imag:.2f}i, {real:.2f} - {imag:.2f}i")


''' Stage 4: Read from file (multiple sets)
File: weather_coeffs_multi.txt
Example content:
1 -3 2
2 5 -3
1 2 5'''

print("\nStage 4: Read from file (multiple sets)")
with open('weather_coeffs_multi.txt', 'r') as f:
    for idx, line in enumerate(f, start=1):
        a, b, c = map(float, line.strip().split())
        D = b**2 - 4*a*c
        print(f"Set {idx}: ", end="")
        if D >= 0:
            root1 = (-b + math.sqrt(D)) / (2*a)
            root2 = (-b - math.sqrt(D)) / (2*a)
            print(f"Roots: {root1:.2f}, {root2:.2f}")
        else:
            real = -b / (2*a)
            imag = math.sqrt(-D) / (2*a)
            print(f"Complex Roots: {real:.2f} + {imag:.2f}i, {real:.2f} - {imag:.2f}i")
