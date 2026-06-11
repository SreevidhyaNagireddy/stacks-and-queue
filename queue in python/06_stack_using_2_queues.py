class Stack:
    def __init__(self):
        self.q1 = []
        self.q2 = []
    def push(self,x):
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.pop(0))
        self.q1,self.q2 = self.q2,self.q1
    def pop(self):
        return self.q1.pop(0)
    def display(self):
        print("Stack: ",self.q1)

s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.push(40)

s.display()

print("Popped:", s.pop())
s.display()
