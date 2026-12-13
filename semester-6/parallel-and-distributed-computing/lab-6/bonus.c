#include <stdio.h>
#include <stdlib.h>
#include <mpi.h>

#define N 4  // Matrix dimension size (NxN)

int main(int argc, char** argv) {
    int rank, size;
    int matrix[N][N];
    int vector[N];
    int local_row[N];
    int local_result;
    int final_result[N];

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (size != N) {
        if (rank == 0) {
            printf("Error: This bonus program strictly requires -np %d processes.\n", N);
        }
        MPI_Finalize();
        return 1;
    }

    // Step 1: Initialize full matrix and vector structures on Process 0
    if (rank == 0) {
        printf("Initial Matrix (Process 0):\n");
        for (int i = 0; i < N; i++) {
            vector[i] = i + 1; // Vector: [1, 2, 3, 4]
            for (int j = 0; j < N; j++) {
                matrix[i][j] = (i + 1) * (j + 1);
                printf("%2d ", matrix[i][j]);
            }
            printf("\n");
        }
        printf("\nInitial Vector:\n[ ");
        for (int i = 0; i < N; i++) printf("%d ", vector[i]);
        printf("]\n\n");
    }

    // Step 2: Broadcast the shared Vector to all nodes
    MPI_Bcast(vector, N, MPI_INT, 0, MPI_COMM_WORLD);

    // Step 3: Scatter Matrix rows so each process gets 1 row
    MPI_Scatter(matrix, N, MPI_INT, local_row, N, MPI_INT, 0, MPI_COMM_WORLD);

    // Step 4: Each process computes 1 element of the result vector
    local_result = 0;
    for (int j = 0; j < N; j++) {
        local_result += local_row[j] * vector[j];
    }
    printf("Process %d calculated row dot product = %d\n", rank, local_result);

    // Step 5: Gather local results back to Process 0
    MPI_Gather(&local_result, 1, MPI_INT, final_result, 1, MPI_INT, 0, MPI_COMM_WORLD);

    // Step 6: Master process displays the final assembled vector
    if (rank == 0) {
        printf("\n=== FINAL RESULT VECTOR ===\n[ ");
        for (int i = 0; i < N; i++) {
            printf("%d ", final_result[i]);
        }
        printf("]\n");
    }

    MPI_Finalize();
    return 0;
}
