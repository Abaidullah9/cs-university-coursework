#include <stdio.h>
#include <stdlib.h>
#include <mpi.h>

#define ARRAY_SIZE 16

int main(int argc, char** argv) {
    int rank, size;
    int *global_array = NULL;
    int *result_array = NULL;
    int local_size;
    int *local_data;
    int *local_result;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    local_size = ARRAY_SIZE / size;
    local_data = (int *)malloc(local_size * sizeof(int));
    local_result = (int *)malloc(local_size * sizeof(int));

    if (rank == 0) {
        global_array = (int *)malloc(ARRAY_SIZE * sizeof(int));
        result_array = (int *)malloc(ARRAY_SIZE * sizeof(int));

        printf("Original array: ");
        for (int i = 0; i < ARRAY_SIZE; i++) {
            global_array[i] = i + 1;
            printf("%d ", global_array[i]);
        }
        printf("\n\n");
    }

    // Scatter: Distribute distinct slices of data
    MPI_Scatter(global_array, local_size, MPI_INT, 
                local_data, local_size, MPI_INT, 
                0, MPI_COMM_WORLD);

    printf("Process %d: Received [ ", rank);
    for (int i = 0; i < local_size; i++) {
        printf("%d ", local_data[i]);
    }
    printf("]\n");

    // Compute phase: Parallel squaring execution
    for (int i = 0; i < local_size; i++) {
        local_result[i] = local_data[i] * local_data[i];
    }

    // Gather: Re-assemble local calculations into global space
    MPI_Gather(local_result, local_size, MPI_INT, 
               result_array, local_size, MPI_INT, 
               0, MPI_COMM_WORLD);

    if (rank == 0) {
        printf("\nSquared array: ");
        for (int i = 0; i < ARRAY_SIZE; i++) {
            printf("%d ", result_array[i]);
        }
        printf("\n");
        free(global_array);
        free(result_array);
    }

    free(local_data);
    free(local_result);
    MPI_Finalize();
    return 0;
}
