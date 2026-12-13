import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange

# Original dataset
x1 = np.array([-1.0, 0.0, 2.0])
y1 = np.array([2.0, 1.0, 5.0])
poly1 = lagrange(x1, y1)

# Extended dataset adding (1, 1)
x2 = np.array([-1.0, 0.0, 1.0, 2.0])
y2 = np.array([2.0, 1.0, 1.0, 5.0])
poly2 = lagrange(x2, y2)

print("Interpolant 1 (monomial coeffs high->low):", np.poly1d(poly1))
print("Interpolant 2 (monomial coeffs high->low):", np.poly1d(poly2))

x_grid = np.linspace(-1.3, 2.3, 400)

plt.figure(figsize=(8, 5))
plt.plot(x_grid, poly1(x_grid), label=r'$P_2(x) = x^2 + 1$', linewidth=2)
plt.plot(x_grid, poly2(x_grid), '--', label=r'$P_3(x)$ with $(1,1)$ added', linewidth=2)
plt.scatter(x2, y2, color='red', zorder=5, label='Data points')
plt.title('Lagrange Interpolation')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()