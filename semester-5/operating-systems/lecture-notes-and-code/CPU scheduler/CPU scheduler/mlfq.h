#ifndef MLFQ_H
#define MLFQ_H

#include "process.h"

/*
   Multi-Level Feedback Queue Scheduling
   - Multiple queues
   - Processes move between queues based on execution
   - queue_level field used for current queue
*/
void mlfq_schedule(Process processes[], int n, int num_queues, int base_time_quantum);

#endif
