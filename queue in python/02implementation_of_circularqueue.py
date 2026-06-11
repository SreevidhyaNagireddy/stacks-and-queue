class queue:
    def __init__(self,size):
        self.front = -1
        self.rear = -1
        self.size = size
        self.queue = [None]*size
    
    def enqueue(self,item):
        if (self.rear+1)%self.size == self.front:
            print('queue is full')
            return
        if self.rear == -1:
            self.front = 0
            self.rear = 0
            self.queue[self.rear] = item
        else:
            self.rear = (self.rear+1)%self.size
            self.queue[self.rear] = item
        print(item,"inserted\n")
    
    def dequeue(self):
        if self.front == -1:
            print("queue is empty")
            return
        removed = self.queue[self.front]

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front+1)%self.size
        print(removed)
        return removed
    
    def display(self):
        if self.front == -1:
            print("queue is empty")
            return
        print("queue: ",end = " ")
        i = self.front
        while True:
            print(self.queue[i],end = "")
            if i == self.rear:
                break
            i = (i+1)%self.size
        print( )
cq = queue(5)

cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.display()

cq.dequeue()
cq.dequeue()
cq.display()

cq.enqueue(50)
cq.enqueue(60)
cq.display()