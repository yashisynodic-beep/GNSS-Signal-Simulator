import numpy as np
from core.prn_codes import generate_prn
from core.carrier import generate_carrier, generate_time

def generate_signal():
    """
    Generate GNSS-like signal:
    PRN code × carrier wave
    """
    prn = generate_prn()
    carrier = generate_carrier()
    t = generate_time()

    # Match lengths
    prn_upsampled = np.repeat(prn, len(carrier) // len(prn) + 1)
    prn_upsampled = prn_upsampled[:len(carrier)]

    signal = prn_upsampled * carrier

    return signal, t