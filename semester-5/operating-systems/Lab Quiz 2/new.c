#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <pthread.h>
#include <sys/wait.h>
struct Service
{
    char *name;
    int burst;
    int priority;
};
void *thread_func(void *arg)
{
    printf("Thread ID: %lu, Process ID: %d\n", pthread_self(), getpid());
    return NULL;
}
int main()
{
    struct Service services[4] = {
        {"Emergency Treatment", 15, 1},
        {"Lab Test Processing", 8, 3},
        {"Pharmacy Billing", 5, 4},
        {"Doctor Consultation", 10, 2}};
    // Priority Scheduling And Sorting
    for (int i = 0; i < 3; i++)
    {
        for (int j = 0; j < 3 - i; j++)
        {
            if (services[j].priority > services[j + 1].priority)
            {
                struct Service temp = services[j];
                services[j] = services[j + 1];
                services[j + 1] = temp;
            }
        }
    }
    // Calculate Waiting Time and Turnaround Time
    int current_time = 0;
    printf("Service\t\t\tPriority\tBurst\tWaiting Time\tTurnaround Time\n");
    for (int i = 0; i < 4; i++)
    {
        int waiting_time = current_time;
        int turnaround_time = current_time + services[i].burst;
        printf("%s\t%d\t\t%d\t%d\t\t%d\n", services[i].name, services[i].priority, services[i].burst, waiting_time, turnaround_time);
        current_time += services[i].burst;
    }

    for (int i = 0; i < 4; i++)
    {
        pid_t pid = fork();
        if (pid == -1)
        {
            perror("fork failed");
            exit(1);
        }
        else if (pid == 0)
        {
            printf("Service: %s, Process ID: %d, CPU Burst: %d, Priority: %d\n",
                   services[i].name, getpid(), services[i].burst, services[i].priority);

            pthread_t thread1, thread2;
            if (pthread_create(&thread1, NULL, thread_func, NULL) != 0)
            {
                perror("pthread_create failed");
                exit(1);
            }
            if (pthread_create(&thread2, NULL, thread_func, NULL) != 0)
            {
                perror("pthread_create failed");
                exit(1);
            }

            pthread_join(thread1, NULL);
            pthread_join(thread2, NULL);

            exit(0);
        }
        else
        {
            wait(NULL);
        }
    }

    return 0;
}