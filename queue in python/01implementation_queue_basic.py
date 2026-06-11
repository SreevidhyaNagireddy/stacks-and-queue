class queue:
    def __init__(self):
        self.queue = []
    
    def enqueue(self,item):
        self.queue.append(item)
        print(item,"inserted")
    
    def dequeue(self):
        if self.is_empty():
            print("queue is empty")
        else:
            self.queue.pop(0)
    
    def front(self):
        if self.is_empty():
            print("queue is empty")
        else:
            return self.queue[0]
    def is_empty(self):
        return len(self.queue) == 0
    def display(self):
        print("Queue",self.queue)
q = queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()

print("Dequeued:", q.dequeue())
q.display()
print("Front element:", q.front())