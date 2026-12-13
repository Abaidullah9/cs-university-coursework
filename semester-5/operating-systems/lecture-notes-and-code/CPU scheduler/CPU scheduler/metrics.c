#include <stdio.h>
#include "metrics.h"

/*
   Calculate waiting time and turnaround time
   Completion time MUST be set by the scheduling algorithm
*/
void calculate_times(Process processes[], int n)
{
    for (int i = 0; i < n; i++)
    {
        processes[i].turnaround_time =
            processes[i].completion_time - processes[i].arrival_time;

        processes[i].waiting_time =
            processes[i].turnaround_time - processes[i].burst_time;
    }
}

/*
   Calculate average waiting time
*/
float average_waiting_time(Process processes[], int n)
{
    int total_waiting_time = 0;

    for (int i = 0; i < n; i++)
    {
        total_waiting_time += processes[i].waiting_time;
    }

    return (float)total_waiting_time / n;
}

/*
   Calculate average turnaround time
*/
float average_turnaround_time(Process processes[], int n)
{
    int total_turnaround_time = 0;

    for (int i = 0; i < n; i++)
    {
        total_turnaround_time += processes[i].turnaround_time;
    }

    return (float)total_turnaround_time / n;
}

/*
   Print performance metrics of a scheduling algorithm
*/
void print_metrics(const char *algo_name, Process processes[], int n)
{
    calculate_times(processes, n);

    printf("\n----------------------------------------\n");
    printf("Scheduling Algorithm: %s\n", algo_name);
    printf("----------------------------------------\n");
    printf("PID\tAT\tBT\tCT\tWT\tTAT\n");

    for (int i = 0; i < n; i++)
    {
        printf("%d\t%d\t%d\t%d\t%d\t%d\n",
               processes[i].pid,
               processes[i].arrival_time,
               processes[i].burst_time,
               processes[i].completion_time,
               processes[i].waiting_time,
               processes[i].turnaround_time);
    }

    printf("\nAverage Waiting Time    : %.2f\n",
           average_waiting_time(processes, n));
    printf("Average Turnaround Time : %.2f\n",
           average_turnaround_time(processes, n));
}
