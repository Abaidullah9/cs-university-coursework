#include <stdio.h>
#include <stdlib.h>
#include "process.h"
#include "fcfs.h"
#include "sjf.h"
#include "rr.h"
#include "priority.h"
#include "mlq.h"
#include "mlfq.h"

#define MAX_PROCESSES 20

int main() {
    char input_file[100], output_file[100];

    // Ask user for scenario number
    int scenario;
    printf("Enter scenario number (1-10): ");
    if (scanf("%d", &scenario) != 1 || scenario < 1 || scenario > 10) {
        printf("Invalid scenario number! Must be 1-10.\n");
        return 1;
    }

    // Prepare input/output file paths inside CPU SCHEDULAR folder
    snprintf(input_file, sizeof(input_file), "inputs/s%d.txt", scenario);
    snprintf(output_file, sizeof(output_file), "outputs/s%do.txt", scenario);

    // Open input file
    FILE *fp_in = fopen(input_file, "r");
    if (!fp_in) {
        printf("Cannot open input file %s\n", input_file);
        return 1;
    }

    // Redirect stdout to output file
    FILE *fp_out = freopen(output_file, "w", stdout);
    if (!fp_out) {
        printf("Cannot open output file %s\n", output_file);
        fclose(fp_in);
        return 1;
    }

    // Read processes from input file
    Process processes[MAX_PROCESSES];
    int n = 0;
    while (fscanf(fp_in, "%d %d %d %d %d",
                  &processes[n].pid,
                  &processes[n].arrival_time,
                  &processes[n].burst_time,
                  &processes[n].priority,
                  &processes[n].queue_level) == 5)
    {
        processes[n].remaining_time = processes[n].burst_time;
        processes[n].completion_time = 0;
        processes[n].waiting_time = 0;
        processes[n].turnaround_time = 0;
        n++;
    }
    fclose(fp_in);

    if (n == 0) {
        printf("No processes found in input file %s\n", input_file);
        return 1;
    }

    // Temp array for multiple algorithm runs
    Process temp[MAX_PROCESSES];

    // --- Execute all scheduling algorithms ---

    // FCFS
    for (int i = 0; i < n; i++) temp[i] = processes[i];
    fcfs_schedule(temp, n);

    // SJF
    for (int i = 0; i < n; i++) temp[i] = processes[i];
    sjf_schedule(temp, n);

    // Round Robin - three different time quantums
    int rr_quanta[] = {2, 4, 6};
    for (int q = 0; q < 3; q++) {
        for (int i = 0; i < n; i++) temp[i] = processes[i];
        rr_schedule(temp, n, rr_quanta[q]);
    }

    // Priority Scheduling
    for (int i = 0; i < n; i++) temp[i] = processes[i];
    priority_schedule(temp, n);

    // MLQ - queue_level taken from input
    for (int i = 0; i < n; i++) temp[i] = processes[i];
    mlq_schedule(temp, n, 2); // Example: 2 queues

    // MLFQ - initial queue levels from input, 3 queues, base quantum 2
    for (int i = 0; i < n; i++) temp[i] = processes[i];
    mlfq_schedule(temp, n, 3, 2);

    printf("\nAll algorithms executed for %s. Output saved in %s\n", input_file, output_file);

    return 0;
}
