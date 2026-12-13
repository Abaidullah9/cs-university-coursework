#include <stdio.h>
#include <stdbool.h>
#include "mlq.h"
#include "metrics.h"
#include "fcfs.h"  // For FCFS scheduling within a queue
#include "rr.h"    // For RR scheduling within a queue (optional)

#define MAX_QUEUE 10  // Max number of queues

/*
   Multi-Level Queue Scheduling Algorithm
   Each queue has a fixed scheduling policy
   For simplicity:
   - Queue 0 → RR (time quantum = 2)
   - Other queues → FCFS
*/
void mlq_schedule(Process processes[], int n, int num_queues)
{
    int time_quantum = 2;  // For RR queue
    printf("\nMulti-Level Queue Scheduling\n");

    // Process queues one by one
    for (int q = 0; q < num_queues; q++)
    {
        // Count processes in this queue
        int count = 0;
        for (int i = 0; i < n; i++)
        {
            if (processes[i].queue_level == q)
                count++;
        }

        if (count == 0) continue;  // Skip empty queues

        // Create array of processes in this queue
        Process queue_processes[count];
        int idx = 0;
        for (int i = 0; i < n; i++)
        {
            if (processes[i].queue_level == q)
                queue_processes[idx++] = processes[i];
        }

        // Apply scheduling per queue
        if (q == 0)
        {
            // RR for first queue
            rr_schedule(queue_processes, count, time_quantum);
        }
        else
        {
            // FCFS for other queues
            fcfs_schedule(queue_processes, count);
        }

        // Update original process array with completion times
        idx = 0;
        for (int i = 0; i < n; i++)
        {
            if (processes[i].queue_level == q)
            {
                processes[i].completion_time = queue_processes[idx].completion_time;
                idx++;
            }
        }
    }

    // Print overall metrics
    print_metrics("Multi-Level Queue (MLQ) Scheduling", processes, n);
}
