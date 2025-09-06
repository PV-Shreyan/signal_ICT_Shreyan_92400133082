import numpy as np
import matplotlib.pyplot as plt
from unitary_signals import unit_step, unit_impulse, ramp_signal
from trigonometric_signals import sine_wave, cosine_wave
from operations import time_shift, signal_addition, signal_multiplication

# Task 1: Generate and plot a unit step signal and a unit impulse signal of length 20.
n = np.arange (-10, 11)
u = unit_step (n)
delta = unit_impulse (n)

# Task 2: Generate a sine wave of amplitude 2, frequency 5 Hz, phase 0, over t = 0 to 1 sec.
t = np.linspace (0, 1, 500)
sine = sine_wave (2, 5, 0, t)

# Task 3: Perform time shifting on the sine wave by +5 units and plot both original and shifted signals.
shifted_sine = time_shift (sine, 5)
plt.plot (t, sine, label = "Original Sine")
plt.plot (t, shifted_sine, label = "Shifted Sine (+5)")
plt.title ("Time Shifted Sine Wave")
plt.xlabel ("Time (s)")
plt.ylabel ("Amplitude (m)")
plt.legend ()
plt.grid (True)
plt.show ()

# Task 4: Perform addition of the unit step and ramp signal and plot the result.
ramp = ramp_signal (n)
added = signal_addition (u, ramp)
plt.stem (n[:len(added)], added, basefmt=" ")
plt.title ("Addition of Unit Step and Ramp Signal")
plt.xlabel ("n")
plt.ylabel ("Amplitude (m)")
plt.grid (True)
plt.show ()

# Task 5: Multiply a sine and cosine wave of same frequency and plot the result.
cosine = cosine_wave (2, 5, 0, t)
product = signal_multiplication (sine, cosine)
plt.plot (t[:len(product)], product)
plt.title ("Multiplication of Sine and Cosine Wave")
plt.xlabel ("Time (s)")
plt.ylabel ("Amplitude (m)")
plt.grid (True)
plt.show ()
