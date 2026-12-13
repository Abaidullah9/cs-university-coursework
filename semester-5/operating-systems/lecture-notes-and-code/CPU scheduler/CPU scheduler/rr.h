#ifndef RR_H
#define RR_H

#include "process.h"

/*
   Round Robin Scheduling
   Preemptive algorithm with time quantum
*/
void rr_schedule(Process processes[], int n, int time_quantum);

#endif
