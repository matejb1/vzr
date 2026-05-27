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

    np.random.seed(SEED)
    data = np.random.randint(0, N, N, dtype=np.int32)
    local_data = data[rank*local_n:rank*local_n+local_n]
    data = None

    comm.Barrier()
    start = MPI.Wtime()

    odd_even_sort(comm, local_data, local_n)

    end = MPI.Wtime()
    comm.Barrier()

    sorted_data = None

    if rank == 0:
        sorted_data = np.empty(N, dtype=np.int32)


    comm.Gather(local_data, sorted_data, root=0)

    if rank == 0:
        print(np.all(sorted_data[:-1] <= sorted_data[1:]))
        print(f"Sorting took: {end - start}")

def odd_even_sort(comm, local_data, local_n):
    local_data.sort()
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

        merged = np.concatenate((local_data, recv_data))
        merged.partition(local_n)
        if rank < partner:
            merged[:local_n] = np.sort(merged[:local_n], kind="mergesort")
            local_data[:] = merged[:local_n]
        else:
            merged[local_n:] = np.sort(merged[local_n:], kind="mergesort")
            local_data[:] = merged[local_n:]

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
