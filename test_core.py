import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.signal_generator import generate_signal
import matplotlib.pyplot as plt

signal, t = generate_signal()

plt.plot(t[:1000], signal[:1000])
plt.title("GNSS Signal (Sample)")
plt.show()

if __name__ == "__main__":
    print("Signal generated successfully. Sample values:")
    print(signal[:10])