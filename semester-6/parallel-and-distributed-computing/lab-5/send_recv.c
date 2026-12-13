#include <mpi.h>
#include <stdio.h>
int main(int argc, char** argv) {
    int rank, size;
    int number;
    MPI_Status status;
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    if (rank == 0) {
        // Process 0 sends
        number = 42;
        printf("Process 0: Sending number %d to Process 1\n", number);
        MPI_Send(&number, 1, MPI_INT, 1, 0, MPI_COMM_WORLD);
        printf("Process 0: Sent!\n");
    } else if (rank == 1) {
        // Process 1 receives
        printf("Process 1: Waiting to receive...\n");
        MPI_Recv(&number, 1, MPI_INT, 0, 0, MPI_COMM_WORLD, &status);
        printf("Process 1: Received number %d from Process 0\n", number);
    }
    MPI_Finalize();
    return 0;
}