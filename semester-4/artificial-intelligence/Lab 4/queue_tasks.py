class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.empty():
            return self.queue.pop(0)
        else:
            raise IndexError("Dequeue from an empty queue")

    def front(self):
        if not self.empty():
            return self.queue[0]
        else:
            raise IndexError("Front from an empty queue")

    def rear(self):
        if not self.empty():
            return self.queue[-1]
        else:
            raise IndexError("Rear from an empty queue")

    def empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print("Front:", q.front()) 
print("Rear:", q.rear())    
print("Dequeue:", q.dequeue())  
print("Size:", q.size())    
print("Empty:", q.empty()) 