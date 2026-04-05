import numpy as np

def generate_prn(length=1023):
    """
    Generate PRN sequence using simple LFSR (Linear Feedback Shift Register)
    """
    reg = [1] * 10  # 10-bit register
    prn = []
    
    for _ in range(length):
        output = reg[-1]
        prn.append(output)

        # XOR feedback (tap positions)
        new_bit = reg[2] ^ reg[9]

        reg = [new_bit] + reg[:-1]

    # Convert {0,1} → {-1, +1}
    prn = np.array(prn)
    prn = np.where(prn == 0, -1, 1)

    return prn