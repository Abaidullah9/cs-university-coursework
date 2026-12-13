#ifndef METRICS_H
#define METRICS_H

#include "process.h"

/* 
   Performance metric function prototypes
   These functions are algorithm-independent
*/

// Calculate waiting time and turnaround time for each process
void calculate_times(Process processes[], int n);

// Calculate average waiting time
float average_waiting_time(Process processes[], int n);

// Calculate average turnaround time
float average_turnaround_time(Process processes[], int n);

// Print performance results of an algorithm
void print_metrics(const char *algo_name, Process processes[], int n);

#endif
