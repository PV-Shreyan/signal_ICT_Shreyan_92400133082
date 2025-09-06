import numpy as np
import matplotlib.pyplot as plt

# Generates a sine wave
def sine_wave (A, f, phi, t):
    
    y = A * np.sin (2 * np.pi * f * t + phi)
    plt.plot (t, y)
    plt.title (f"Sine Wave: Amplitude = {A}m, frequency = {f}Hz, phi = {phi}")
    plt.xlabel ("Time (s)")
    plt.ylabel ("Amplitude (m)")
    plt.grid (True)
    plt.show ()
    return y

# Generates a cosine wave
def cosine_wave (A, f, phi, t):

    y = A * np.cos (2 * np.pi * f * t + phi)
    plt.plot (t, y)
    plt.title (f"Cosine Wave: Amplitude = {A}m, frequency = {f}Hz, phi = {phi}")
    plt.xlabel ("Time (s)")
    plt.ylabel ("Amplitude (m)")
    plt.grid (True)
    plt.show ()
    return y

# Generates an exponential signal
def exponential_signal (A, a, t):
    
    y = A * np.exp (a * t)
    plt.plot (t, y)
    plt.title (f"Exponential Signal: Amplitude = {A}m, a = {a}")
    plt.xlabel ("Time (s)")
    plt.ylabel ("Amplitude (m)")
    plt.grid (True)
    plt.show ()
    return y
