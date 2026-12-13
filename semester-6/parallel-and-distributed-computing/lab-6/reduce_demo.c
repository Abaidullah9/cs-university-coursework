#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <mpi.h>

int main(int argc, char** argv) {
    int rank, size;
    int local_value;
    int global_sum, global_max, global_min;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    // Seed random numbers distinctly using rank offset
    srand(time(NULL) + rank);
    local_value = rand() % 100;
    printf("Process %d: local value = %d\n", rank, local_value);

    // Calculate statistical reductions
    MPI_Reduce(&local_value, &global_sum, 1, MPI_INT, MPI_SUM, 0, MPI_COMM_WORLD);
    MPI_Reduce(&local_value, &global_max, 1, MPI_INT, MPI_MAX, 0, MPI_COMM_WORLD);
    MPI_Reduce(&local_value, &global_min, 1, MPI_INT, MPI_MIN, 0, MPI_COMM_WORLD);

    if (rank == 0) {
        printf("\n=== GLOBAL STATISTICS ===\n");
        printf("Sum: %d\n", global_sum);
        printf("Max: %d\n", global_max);
        printf("Min: %d\n", global_min);
        printf("Average: %.2f\n", (float)global_sum / size);
    }

    MPI_Finalize();
    return 0;
}
