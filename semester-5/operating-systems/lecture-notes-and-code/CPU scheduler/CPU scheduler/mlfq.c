#include <stdio.h>
#include <stdbool.h>
#include "mlfq.h"
#include "metrics.h"

/*
   Multi-Level Feedback Queue Scheduling
   - Preemptive
   - Processes move to lower priority queue if not finished
   - Base time quantum doubles per lower-level queue
*/
void mlfq_schedule(Process processes[], int n, int num_queues, int base_time_quantum)
{
    int current_time = 0;
    int completed = 0;
    int remaining[n];

    for (int i = 0; i < n; i++)
    {
        remaining[i] = processes[i].burst_time;
        if (processes[i].queue_level >= num_queues) // safety
            processes[i].queue_level = num_queues - 1;
    }

    printf("\nMulti-Level Feedback Queue Scheduling\n");

    while (completed < n)
    {
        bool idle = true;

        for (int i = 0; i < n; i++)
        {
            if (processes[i].arrival_time <= current_time && remaining[i] > 0)
            {
                idle = false;

                int q_level = processes[i].queue_level;
                int time_quantum = base_time_quantum * (1 << q_level); // quantum doubles per queue
                int exec_time = remaining[i] < time_quantum ? remaining[i] : time_quantum;

                remaining[i] -= exec_time;
                current_time += exec_time;

                if (remaining[i] == 0)
                {
                    processes[i].completion_time = current_time;
                    completed++;
                }
                else
                {
                    // Move to lower priority queue if not finished
                    if (q_level + 1 < num_queues)
                        processes[i].queue_level++;
                }
            }
        }

        if (idle)
            current_time++;
    }

    // Print metrics
    print_metrics("Multi-Level Feedback Queue (MLFQ)", processes, n);
}
