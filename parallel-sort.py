from numba import njit
import numpy as np
from mpi4py import MPI

N = 1024*1024*128
SEED = 42

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

def main():
    local_n = N // size
    data = None

    if rank == 0:
        np.random.seed(SEED)
        data = np.random.randint(0, N, N, dtype=np.int32)
        #print(data)


    local_data = np.zeros(local_n, dtype=np.int32)
    comm.Scatter(data, local_data, root=0)

    #start = time()
    comm.Barrier()
    start = MPI.Wtime()

    odd_even_sort(comm, local_data, local_n)

    #end = time()
    comm.Barrier()
    end = MPI.Wtime()

    sorted_data = None

    if rank == 0:
        sorted_data = np.empty(N, dtype=np.int32)


    comm.Gather(local_data, sorted_data, root=0)
    if rank == 0:
        print(f"Sorting took: {end - start}")
        #print(sorted_data)

def odd_even_sort(comm, local_data, local_n):
    local_data.sort()
    # local_data = np.sort(local_data)
    recv_data = np.empty(local_n, dtype=np.int32)

    for phase in range(size):
        partner = choose_partner(phase)

        if partner < 0 or partner >= size:
            continue

        comm.Sendrecv(
            sendbuf=local_data,
            dest=partner,
            recvbuf=recv_data,
            source=partner
        )

        if rank < partner:
            local_data[:] = merge_small(local_data, recv_data)
        else:
            local_data[:] = merge_large(local_data, recv_data)

@njit(cache=True)
def merge_large(local, received):
    n = len(local)
    result = np.empty(n, dtype=local.dtype)
    i = j = k = n - 1
    while i >= 0 and j >= 0 and k >= 0:
        if local[i] >= received[j]:
            result[k] = local[i]
            i -= 1
        else:
            result[k] = received[j]
            j -= 1
        k -= 1

    while i >= 0 and k >= 0:
        result[k] = local[i]
        i -= 1
        k -= 1

    while j >= 0 and k >= 0:
        result[k] = received[j]
        j -= 1
        k -= 1
    return result

@njit(cache=True)
def merge_small(local, received):
    n = len(local)
    result = np.empty(n, dtype=local.dtype)
    i = j = k = 0
    while i < n and j < n and k < n:
        if local[i] <= received[j]:
            result[k] = local[i]
            i += 1
        else:
            result[k] = received[j]
            j += 1
        k += 1

    while i < n and k < n:
        result[k] = local[i]
        i += 1
        k += 1

    while j < n and k < n:
        result[k] = received[j]
        j += 1
        k += 1
    return result

def choose_partner(phase):
    if phase % 2 == 0:
        if rank % 2 == 0:
            partner = rank + 1
        else:
            partner = rank - 1
    else:
        if rank % 2 == 0:
            partner = rank - 1
        else:
            partner = rank + 1
    return partner



if __name__ == "__main__":
    main()
