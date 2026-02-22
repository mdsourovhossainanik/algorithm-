# import math
# def f(x):
#     return x*x*x-2*x-5
# def Bisection_method(a,b,tolerance=0.0001):
#     if (f(a)*f(b)>=0):
#         print("Please enter correct values.")
#         return
#     iteration=0
#     root=a
#     while ((b-a)>=tolerance):
#         root=(a+b)/2
#         iteration+=1
#         if math.fabs(f(root))<tolerance:
#             break
#         elif (f(a)*f(root)<0):
#             b=root
#         else:
#             a=root
#     print("The root is: ",root," and iteration is: ",iteration)            
# a=float(input("Enter 1st real number:"))
# b=float(input("Enter 2nd real number:"))
# Bisection_method(a,b)

import math
import matplotlib.pyplot as plt
import numpy as np

# Function definition
def f(x):
    return x*x*x - 2*x - 5

# Bisection Method
def Bisection_method(a, b, tolerance=0.0001):
    if (f(a) * f(b)) >= 0:
        print("Please enter correct values.")
        return None
    
    iteration = 0
    root = a
    while (b - a) >= tolerance:
        root = (a + b) / 2
        iteration += 1
        
        if math.fabs(f(root)) < tolerance:
            break
        elif f(a) * f(root) < 0:
            b = root
        else:
            a = root
    
    print("The root is:", root, "and iteration is:", iteration)
    return root

# Input interval
a = float(input("Enter 1st real number: "))
b = float(input("Enter 2nd real number: "))

# Run Bisection method
root = Bisection_method(a, b)

# Plotting the function
x = np.linspace(a-1, b+1, 400)  # Plot range a little wider than interval
y = f(x)

plt.plot(x, y, label='f(x) = x³ - 2x - 5')
plt.axhline(0, color='black', linewidth=0.5)  # x-axis

if root is not None:
    plt.scatter(root, f(root), color='red', label=f'Root approx: {root:.5f}', zorder=5)

plt.title('Graph of f(x) and root by Bisection Method')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
 
plt.show()
 


