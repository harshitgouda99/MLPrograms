import matplotlib.pyplot as plt
import numpy as np

# Q12-Q14 (Analytical Derivatives):
# Q12: f(x) = 3x^2 + 5x + 2 -> f'(x) = 6x + 5
# Q13: f(x) = x^3 + 4x^2 + 6x + 5 -> f'(x) = 3x^2 + 8x + 6
# Q14: f(x) = 2x^2 + 3x at x = 2 -> f'(x) = 4x + 3, f'(2) = 11

# Q15. Gradient descent on f(x) = x^2 (x0 = 4, learning rate = 0.1, 5 iterations)
x, pts = 4.0, [4.0]
for i in range(5):
    x = x - 0.1 * (2 * x)
    pts.append(x)
    print("Iteration", i + 1, ": x =", round(x, 5))

# Q16. Plot f(x) = x^2 and display the gradient descent updates
t = np.linspace(-4.5, 4.5, 100)
plt.plot(t, t**2)
plt.plot(pts, [p**2 for p in pts], 'ro--')
plt.title("Gradient Descent on f(x)=x^2")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
