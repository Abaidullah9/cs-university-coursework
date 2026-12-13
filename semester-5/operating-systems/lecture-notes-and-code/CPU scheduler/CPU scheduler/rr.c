#include <stdio.h>
#include <stdbool.h>
#include "rr.h"
#include "metrics.h"

/*
   Round Robin Scheduling Algorithm
   Preemptive scheduling using time quantum
*/
void rr_schedule(Process processes[], int n, int time_quantum)
{
    int current_time = 0;
    int completed = 0;
    int remaining[n];

    // Initialize remaining time
    for (int i = 0; i < n; i++)
    {
        remaining[i] = processes[i].burst_time;
    }

    printf("\nTime Quantum: %d\n", time_quantum);

    while (completed < n)
    {
        bool idle = true;

        for (int i = 0; i < n; i++)
        {
            // Process is arrived and has remaining time
            if (processes[i].arrival_time <= current_time && remaining[i] > 0)
            {
                idle = false;

                // Execute for min(time_quantum, remaining_time)
                int exec_time = remaining[i] < time_quantum ? remaining[i] : time_quantum;
                remaining[i] -= exec_time;
                current_time += exec_time;

                // If process finished
                if (remaining[i] == 0)
                {
                    processes[i].completion_time = current_time;
                    completed++;
                }
            }
        }

        // If no process is ready, increment time
        if (idle)
        {
            current_time++;
        }
    }

    // Print metrics
    print_metrics("Round Robin (RR)", processes, n);
}
