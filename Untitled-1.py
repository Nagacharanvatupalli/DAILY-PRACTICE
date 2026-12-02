import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(-10,10,100)
y=x**2+4*x+10
plt.plot(x,y)
plt.grid(True)
plt.show()