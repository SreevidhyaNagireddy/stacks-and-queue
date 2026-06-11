import heapq

class heapp:
    def __init__(self):
        self.heap = []
    def insert(self,priority,value):
        heapq.heappush(self.heap,(priority,value))
    def delete(self):
        if not self.heap:
            print("queue is empty")
            return
        return heapq.heappop(self.heap)
    def display(self):
        return self.heap
pq = heapp()
pq.insert(2, "Task A")
pq.insert(1, "Task B")
pq.insert(3, "Task C")
print("Queue:", pq.display())
print("Deleted:", pq.delete())
print("Queue:", pq.display())