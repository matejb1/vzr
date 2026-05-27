from time import time
import numpy as np
from numba import njit

N = 1024*1024*128
SEED = 42

@njit
def sort_numba(data):
    data.sort()


np.random.seed(SEED)
data = np.random.randint(0, N, N)

start = time()
# data.sort()
sort_numba(data)
end = time()

print(f"Sorting took: {end - start}")
