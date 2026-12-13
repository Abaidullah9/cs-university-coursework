#ifndef PRIORITY_H
#define PRIORITY_H

#include "process.h"

/*
   Priority Scheduling
   Non-preemptive algorithm
   Lower number = higher priority (priority 1 > 2)
*/
void priority_schedule(Process processes[], int n);

#endif
