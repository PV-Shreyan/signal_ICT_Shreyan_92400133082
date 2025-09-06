import numpy as np
import matplotlib.pyplot as plt

# Generates a unit step signal
def unit_step(n):
    
    u = np.where (n >= 0, 1, 0)
    plt.stem (n, u, basefmt=" ")
    plt.title ("Unit Step Signal")
    plt.xlabel ("n")
    plt.ylabel ("u[n]")
    plt.grid (True)
    plt.show ()
    return u

# Generates a unit impulse signal
def unit_impulse (n):
    
    delta = np.where (n == 0, 1, 0)
    plt.stem (n, delta, basefmt=" ")
    plt.title ("Unit Impulse Signal")
    plt.xlabel ("n")
    plt.ylabel ("delta[n]")
    plt.grid (True)
    plt.show ()
    return delta

# Generates a ramp signal
def ramp_signal (n):
    
    r = np.where (n >= 0, n, 0)
    plt.stem (n, r, basefmt=" ")
    plt.title ("Ramp Signal")
    plt.xlabel ("n")
    plt.ylabel ("r[n]")
    plt.grid (True)
    plt.show ()
    return r
