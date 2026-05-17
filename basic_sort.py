from time import time
import numpy as np
N = 1024*1024*128
SEED = 42


np.random.seed(SEED)
data = np.random.randint(0, N, N)
start = time()
# data = np.sort(data)
data = sorted(data)
end = time()
print(f"Sorting took: {end - start}")
# print(data)
# Sorting took: 134.28155159950256 ---> običajen sort: N = 1024*1024*128, SEED = 42 uporaba funkcije sorted
# Sorting took: 1.9776582717895508 ---> : N = 1024*1024*128, SEED = 42 uporaba funkcije np.sort