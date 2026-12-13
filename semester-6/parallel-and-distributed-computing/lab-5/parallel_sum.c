#include <mpi.h>
#include <stdio.h>
#include <stdlib.h>
#define ARRAY_SIZE 1000000
int main(int argc, char** argv) {
    int rank, size;
    int* array = NULL;
    int local_size, local_start;
    long long local_sum = 0, global_sum = 0;
    double start_time, end_time, elapsed_time;
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    // Process 0 creates and initializes array
    if (rank == 0) {
        printf("Parallel Array Sum with %d processes\n", size);
        printf("Array size: %d\n\n", ARRAY_SIZE);
        array = (int*)malloc(ARRAY_SIZE * sizeof(int));
        for (int i = 0; i < ARRAY_SIZE; i++) {
            array[i] = rand() % 100;
        }
    }
    // Calculate local portion for each process
    local_size = ARRAY_SIZE / size;
    local_start = rank * local_size;
    // Allocate local array
    int* local_array = (int*)malloc(local_size * sizeof(int));
    // Distribute data to all processes
    MPI_Scatter(array, local_size, MPI_INT,
                local_array, local_size, MPI_INT,
                0, MPI_COMM_WORLD);
    // Start timing
    MPI_Barrier(MPI_COMM_WORLD); // Synchronize
    start_time = MPI_Wtime();
    // Each process calculates sum of its portion
    for (int i = 0; i < local_size; i++) {
        local_sum += local_array[i];
    }
    printf("Process %d: Local sum = %lld\n", rank, local_sum);
    // Collect all local sums
    MPI_Reduce(&local_sum, &global_sum, 1, MPI_LONG_LONG,
               MPI_SUM, 0, MPI_COMM_WORLD);
    // End timing
    MPI_Barrier(MPI_COMM_WORLD);
    end_time = MPI_Wtime();
    elapsed_time = end_time - start_time;
    // Process 0 prints results
    if (rank == 0) {
        printf("\n=== RESULTS ===\n");
        printf("Global Sum: %lld\n", global_sum);
        printf("Time taken: %f seconds\n", elapsed_time);
        printf("\nCompare this with Week 4 serial version!\n");
        free(array);
    }
    free(local_array);
    MPI_Finalize();
    return 0;
}