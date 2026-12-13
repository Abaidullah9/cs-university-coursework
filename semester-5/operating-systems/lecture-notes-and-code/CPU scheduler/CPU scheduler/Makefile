CC = gcc
CFLAGS = -Wall -std=c99

SRCS = main.c fcfs.c sjf.c rr.c priority.c mlq.c mlfq.c metrics.c

OUT = scheduler

all: $(OUT)

$(OUT): $(SRCS)
	$(CC) $(CFLAGS) $(SRCS) -o $(OUT)

clean:
	rm -f $(OUT)
