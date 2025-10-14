import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 100)
y_sin = np.sin(x)
y_cos = np.cos(x)
y_tan = np.tan(x)

plt.plot(x, y_sin, label='sin(x)')
plt.plot(x, y_cos, label='cos(x)')
plt.plot(x, y_tan, label='tan(x)')

plt.xlabel('x')
plt.ylabel('y')
plt.ylim(-10, 10)  # Add this before savefig/show

plt.legend()
plt.savefig('plots.png')
plt.savefig('plots.pdf')
plt.show()