#include <stdio.h>
#include "priority.h"
#include "metrics.h"

/*
   Non-preemptive Priority Scheduling Algorithm
*/
void priority_schedule(Process processes[], int n)
{
    int current_time = 0;
    int completed = 0;
    int is_completed[n];

    for (int i = 0; i < n; i++)
        is_completed[i] = 0;

    while (completed < n)
    {
        int idx = -1;
        int highest_priority = 1e9;

        // Find highest priority among arrived processes
        for (int i = 0; i < n; i++)
        {
            if (processes[i].arrival_time <= current_time && !is_completed[i])
            {
                if (processes[i].priority < highest_priority)
                {
                    highest_priority = processes[i].priority;
                    idx = i;
                }
                // Tie-breaker: earlier arrival
                else if (processes[i].priority == highest_priority)
                {
                    if (processes[i].arrival_time < processes[idx].arrival_time)
                        idx = i;
                }
            }
        }

        // No process arrived yet
        if (idx == -1)
        {
            current_time++;
        }
        else
        {
            current_time += processes[idx].burst_time;
            processes[idx].completion_time = current_time;
            is_completed[idx] = 1;
            completed++;
        }
    }

    // Print metrics
    print_metrics("Priority Scheduling (Non-Preemptive)", processes, n);
}
