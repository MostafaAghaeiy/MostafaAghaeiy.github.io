import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate


# Define the joint PDF p_{X,Y}(x,y)
def p_xy(x, y):
    # Check triangular region (-1 < x < 0, 0 < y < x+1)
    if (-1 < x < 0) and (0 < y < x + 1):
        return 2 / 3
    # Check rectangular region (0 < x < 1, 0 < y < 1)
    elif (0 <= x <= 1) and (0 <= y <= 1):
        return 2 / 3
    else:
        return 0.0


# Analytical solution for p_U(u)
def p_u_analytical(u):
    if u < -1 or u > 2:
        return 0.0
    elif -1 <= u <= 1:
        return (u + 1) / 3
    else:
        return (2 / 3) * (2 - u)


# Generate u values for plotting
u_values = np.linspace(-1.5, 2.5, 300)
analytical = [p_u_analytical(u) for u in u_values]

# Plot analytical results
plt.figure(figsize=(10, 6))
plt.plot(u_values, analytical, label='Analytical', lw=2)
plt.xlabel('u')
plt.ylabel('$p_U(u)$')
plt.legend()
plt.title('Analytical PDF of $U = X + Y$')
plt.grid(True)
plt.show()

# Verify normalization of the analytical PDF
total_integral_analytical = integrate.quad(p_u_analytical, -1, 2)[0]
print(f"Integral of analytical p_U(u) over [-1, 2]: {total_integral_analytical:.6f}")


# Define p_U(u) from previous problem
def p_U(u):
    if u < -1 or u > 2:
        return 0.0
    elif -1 <= u <= 1:
        return (u + 1) / 3
    else:
        return (2 / 3) * (2 - u)


# Define p_V(v) (uniform on [0,1])
def p_V(v):
    return 1.0 if (0 <= v <= 1) else 0.0


# Convolution to compute p_Z(z) = p_U * p_V
def p_Z_analytical(z):
    if z < -1 or z > 3:
        return 0.0
    elif -1 <= z <= 0:
        return (z + 1) ** 2 / 6
    elif 0 <= z <= 1:
        return (2 * z + 1) / 6
    elif 1 <= z <= 2:
        return (-3 * z ** 2 + 8 * z - 2) / 6
    elif 2 <= z <= 3:
        return (z ** 2 / 3) - 2 * z + 3


# Generate z values and plot
z_values = np.linspace(-1.5, 3.5, 500)
analytical = [p_Z_analytical(z) for z in z_values]

# Plot
plt.figure(figsize=(10, 6))
plt.plot(z_values, analytical, label='Analytical', lw=2)
plt.xlabel('$z$')
plt.ylabel('$p_Z(z)$')
plt.legend()
plt.title('Analytical PDF of $Z = X + Y + V$')
plt.grid(True)
plt.show()

# Verify normalization
total_integral = integrate.quad(p_Z_analytical, -1, 3)[0]
print(f"Integral of analytical p_Z(z) over [-1, 3]: {total_integral:.6f}")
