import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import dblquad, quad

# Define the joint probability density function p_XY(x, y)
def p_XY(x, y, a):
    if abs(x) + abs(y) <= 1:
        return a * (1 - abs(x) - abs(y))
    else:
        return 0

# Part 1-1: Draw the region where p_XY(x, y) != 0
def draw_region():
    x = np.linspace(-1, 1, 400)
    y = np.linspace(-1, 1, 400)
    X, Y = np.meshgrid(x, y)
    Z = np.zeros_like(X)
    for i in range(len(x)):
        for j in range(len(y)):
            Z[j, i] = p_XY(X[j, i], Y[j, i], a=1)  # Use a=1 for visualization

    plt.figure(figsize=(6, 6))
    plt.contourf(X, Y, Z, levels=50, cmap='viridis')
    plt.colorbar(label='$p_{XY}(x, y)$')
    plt.title("Region where $p_{XY}(x, y) \\neq 0$")
    plt.xlabel("$x$")
    plt.ylabel("$y$")
    plt.grid()
    plt.show()

# Part 1-2: Calculate a and plot p_X(x)
def calculate_a():
    # Integrate p_XY(x, y) over the region |x| + |y| <= 1
    integral, _ = dblquad(lambda y, x: p_XY(x, y, a=1), -1, 1, lambda x: -(1 - abs(x)), lambda x: (1 - abs(x)))
    a = 1 / integral
    print(f"Calculated value of a: {a}")
    return a

def plot_p_X(a):
    x_values = np.linspace(-1, 1, 100)
    p_X_values = [quad(lambda y: p_XY(x, y, a), -(1 - abs(x)), (1 - abs(x)))[0] for x in x_values]

    plt.figure(figsize=(6, 4))
    plt.plot(x_values, p_X_values, label='$p_X(x)$')
    plt.title("Marginal PDF $p_X(x)$")
    plt.xlabel("$x$")
    plt.ylabel("Density")
    plt.grid()
    plt.legend()
    plt.show()

# Part 1-3: Calculate the mean value of X
def calculate_mean_X(a):
    mean_X, _ = quad(lambda x: x * quad(lambda y: p_XY(x, y, a), -(1 - abs(x)), (1 - abs(x)))[0], -1, 1)
    print(f"Mean value of X: {mean_X}")

# Part 1-4: Check if p_XY(x, y) == p_X(x) * p_Y(y) for all x and y
def marginal_p_X(x, a):
    if abs(x) <= 1:
        result, _ = quad(lambda y: p_XY(x, y, a), -(1 - abs(x)), (1 - abs(x)))
        return result
    else:
        return 0

def marginal_p_Y(y, a):
    if abs(y) <= 1:
        result, _ = quad(lambda x: p_XY(x, y, a), -(1 - abs(y)), (1 - abs(y)))
        return result
    else:
        return 0

def check_independence(a):
    x_values = np.linspace(-1, 1, 50)
    y_values = np.linspace(-1, 1, 50)
    independent = True

    for x in x_values:
        for y in y_values:
            if abs(x) + abs(y) <= 1:
                joint = p_XY(x, y, a)
                p_X_val = marginal_p_X(x, a)
                p_Y_val = marginal_p_Y(y, a)
                marginal_product = p_X_val * p_Y_val

                if not np.isclose(joint, marginal_product, atol=1e-5):
                    independent = False
                    break
        if not independent:
            break

    if independent:
        print("X and Y are independent.")
    else:
        print("X and Y are NOT independent.")

# Part 1-5: Check if X and Y are uncorrelated
def check_uncorrelated(a):
    E_XY, _ = dblquad(lambda y, x: x * y * p_XY(x, y, a), -1, 1, lambda x: -(1 - abs(x)), lambda x: (1 - abs(x)))
    E_X, _ = quad(lambda x: x * quad(lambda y: p_XY(x, y, a), -(1 - abs(x)), (1 - abs(x)))[0], -1, 1)
    E_Y, _ = quad(lambda y: y * quad(lambda x: p_XY(x, y, a), -(1 - abs(y)), (1 - abs(y)))[0], -1, 1)

    covariance = E_XY - E_X * E_Y
    print(f"Covariance(X, Y): {covariance}")

    if np.isclose(covariance, 0, atol=1e-5):
        print("X and Y are uncorrelated.")
    else:
        print("X and Y are correlated.")

# Main execution
if __name__ == "__main__":
    # Part 1-1: Draw the region
    draw_region()

    # Part 1-2: Calculate a and plot p_X(x)
    a = calculate_a()
    plot_p_X(a)

    # Part 1-3: Calculate the mean value of X
    calculate_mean_X(a)

    # Part 1-4: Check if X and Y are independent
    check_independence(a)

    # Part 1-5: Check if X and Y are uncorrelated
    check_uncorrelated(a)