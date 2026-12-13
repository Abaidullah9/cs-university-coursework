#ifndef PROCESS_H
#define PROCESS_H

/* 
   Process Control Block (PCB)
   This structure is shared by all scheduling algorithms
*/

typedef struct {
    int pid;                // Process ID
    int arrival_time;       // Arrival time
    int burst_time;         // CPU burst time
    int remaining_time;     // Remaining burst time (used in RR, MLFQ)
    int priority;           // Priority (used in Priority Scheduling)
    
    int completion_time;    // Time when process finishes
    int waiting_time;       // Waiting time
    int turnaround_time;    // Turnaround time

    int queue_level;        // Used in MLQ and MLFQ
} Process;

#endif
