import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 1e-3)
y = np.sin(x)

plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("y")
plt.title("A sine wave")
plt.show()
