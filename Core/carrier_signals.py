import numpy as np
from config import SAMPLE_RATE, CARRIER_FREQ, SIGNAL_DURATION

def generate_time():
    return np.arange(0, SIGNAL_DURATION, 1 / SAMPLE_RATE)

def generate_carrier():
    t = generate_time()
    carrier = np.cos(2 * np.pi * CARRIER_FREQ * t)
    return carrier