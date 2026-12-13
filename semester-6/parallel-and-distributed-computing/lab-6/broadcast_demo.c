#include <stdio.h>
#include <mpi.h>

int main(int argc, char** argv) {
    int rank, size;
    int data;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (rank == 0) {
        data = 999;
        printf("Process 0: Broadcasting value %d to all processes\n\n", data);
    }

    // All processes call Bcast to send/receive data
    MPI_Bcast(&data, 1, MPI_INT, 0, MPI_COMM_WORLD);

    printf("Process %d: Received value %d\n", rank, data);

    MPI_Finalize();
    return 0;
}
