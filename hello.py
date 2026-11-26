import numpy as np
rates=np.array([0.07,-0.03,0.05])
money = 100  # Example initial amount
Accumulated = np.prod(1 + rates) * money
print(f"Final amount: {Accumulated:.2f}")