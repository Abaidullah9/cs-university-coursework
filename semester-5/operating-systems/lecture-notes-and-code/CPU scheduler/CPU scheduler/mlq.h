#ifndef MLQ_H
#define MLQ_H

#include "process.h"

/*
   Multi-Level Queue Scheduling
   - Fixed number of queues
   - Each queue has its own scheduling policy
   - Queue level is stored in process.queue_level
*/
void mlq_schedule(Process processes[], int n, int num_queues);

#endif
