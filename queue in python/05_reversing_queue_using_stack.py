class queueq:
    def __init__(self):
        self.queue = []
    def insert(self,x):
        self.queue.append(x)
    def delete(self):
        return self.queue.pop(0)
    def is_empty(self):
        return len(self.queue) == 0
    def display(self):
        print(self.queue)

def reverse(qqueue):
    stack = []
    while not qqueue.is_empty():
        stack.append(qqueue.delete())
    while stack:
        qqueue.insert(stack.pop())
q = queueq()
q.insert(10)
q.insert(20)
q.insert(30)
q.insert(40)

print("Original Queue:")
q.display()

reverse(q)

print("Reversed Queue:")
q.display()