#include <stdio.h>
#include "fcfs.h"
#include "metrics.h"

/*
   First Come First Serve Scheduling Algorithm
*/
void fcfs_schedule(Process processes[], int n)
{
    int current_time = 0;

    // FCFS: processes are assumed to be ordered by arrival time
    for (int i = 0; i < n; i++)
    {
        // If CPU is idle, move time to arrival of next process
        if (current_time < processes[i].arrival_time)
        {
            current_time = processes[i].arrival_time;
        }

        // Process executes completely
        current_time += processes[i].burst_time;

        // Set completion time
        processes[i].completion_time = current_time;
    }

    // Print performance metrics
    print_metrics("First Come First Serve (FCFS)", processes, n);
}
