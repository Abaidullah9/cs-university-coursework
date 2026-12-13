#include <stdio.h>
#include "sjf.h"
#include "metrics.h"

/*
   Shortest Job First Scheduling Algorithm
   Non-preemptive version
*/
void sjf_schedule(Process processes[], int n)
{
    int current_time = 0;
    int completed = 0;
    int is_completed[n];

    // Initialize completed array
    for (int i = 0; i < n; i++)
        is_completed[i] = 0;

    while (completed < n)
    {
        int idx = -1;
        int min_burst = 1e9;

        // Find process with minimum burst time among arrived processes
        for (int i = 0; i < n; i++)
        {
            if (processes[i].arrival_time <= current_time && !is_completed[i])
            {
                if (processes[i].burst_time < min_burst)
                {
                    min_burst = processes[i].burst_time;
                    idx = i;
                }
                // Tie-breaker: earlier arrival
                else if (processes[i].burst_time == min_burst)
                {
                    if (processes[i].arrival_time < processes[idx].arrival_time)
                        idx = i;
                }
            }
        }

        // If no process has arrived, advance time
        if (idx == -1)
        {
            current_time++;
        }
        else
        {
            // Process execution
            current_time += processes[idx].burst_time;
            processes[idx].completion_time = current_time;
            is_completed[idx] = 1;
            completed++;
        }
    }

    // Print performance metrics
    print_metrics("Shortest Job First (SJF)", processes, n);
}
