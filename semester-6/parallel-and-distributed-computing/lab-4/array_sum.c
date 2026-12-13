#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define ARRAY_SIZE 1000000
int main() {
    int* array;
    long long sum = 0;
    clock_t start, end;
    double cpu_time;
    // Allocate memory
    array = (int*)malloc(ARRAY_SIZE * sizeof(int));
    // Initialize with random values
    printf("Initializing array with %d elements...\n", ARRAY_SIZE);
    for (int i = 0; i < ARRAY_SIZE; i++) {
        array[i] = rand() % 100;
    }
    // Start timing
    printf("Calculating sum (SERIAL)...\n");
    start = clock();
    // Calculate sum ONE number at a time
    for (int i = 0; i < ARRAY_SIZE; i++) {
        sum += array[i];
    }
    // End timing
    end = clock();
    cpu_time = ((double)(end - start)) / CLOCKS_PER_SEC;
    // Print results
    printf("\n=== RESULTS ===\n");
    printf("Array Size: %d\n", ARRAY_SIZE);
    printf("Sum: %lld\n", sum);
    printf("Time taken: %f seconds\n", cpu_time);
    printf("This is SERIAL execution (ONE processor)\n");
    printf("\nNote this time - we'll compare with parallel version!\n");
    free(array);
    return 0;
}