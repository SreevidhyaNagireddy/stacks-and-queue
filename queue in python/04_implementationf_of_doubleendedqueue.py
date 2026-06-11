class doubleq():
    def __init__(self,size):
        self.size = size
        self.arr = [None]*size
        self.front = -1
        self.rear = -1
    
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.front == 0 and self.rear == self.size -1) or (self.front == self.rear + 1)
    
    def insert_front(self,value):
        if self.is_full():
            return "queue is full"
        if self.is_empty():
            self.front = 0
            self.rear = 0
        elif self.front == 0:
            self.front = self.size -1
        else:
            self.front -=1
        self.arr[self.front] = value
        print(f"{value} inserted")
    
    def insert_rear(self,value):
        if self.is_full():
            return "queue is full"
        if self.is_empty():
            self.front = 0
            self.rear = 0
        elif self.rear == self.size - 1:
            self.rear = 0
        else:
            self.rear +=1
        self.arr[self.rear] = value
        print(f"{value} inserted")
    
    def delete_front(self):
        if self.is_empty():
            return "queue is empty"
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        elif self.front == self.size - 1:
            self.front = 0
        else:
            self.front +=1
        value = self.arr[self.front] 
        print(f"{value}deleted")
    
    def delete_rear(self):
        if self.is_empty():
            return "queue is empty"
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        elif self.rear == self.size - 1:
            self.rear = 0
        else:
            self.rear -=1
        value = self.arr[self.rear]
        print(f"{value}deleted")
    
    def display(self):
        print("dequeue: ",self.arr)
    
dq = doubleq(5)

dq.insert_rear(10)
dq.insert_rear(20)
dq.insert_front(5)
dq.insert_front(2)

dq.display()

dq.delete_front()
dq.delete_rear()

dq.display()
           

