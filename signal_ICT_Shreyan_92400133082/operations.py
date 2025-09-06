import numpy as np
import matplotlib.pyplot as plt

# Shifts the signal by k units
def time_shift (signal, k):
    
    shifted = np.roll (signal, k)
    return shifted

# Scales the signal in time (downsampling/upsampling)
def time_scale (signal, k):

    if k > 0:
        scaled = signal [::k]
    else:
        scaled = signal
    return scaled

# Adds two signals element-wise
def signal_addition (signal1, signal2):
    
    return signal1 + signal2

# Multiplies two signals element-wise
def signal_multiplication (signal1, signal2):
    
    return signal1 * signal2
