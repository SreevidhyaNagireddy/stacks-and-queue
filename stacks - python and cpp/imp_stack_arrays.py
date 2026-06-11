class stack:
    def __init__(self,data):
        self.stack = []
        self.data = data
    def isempty(self):
        return len(self.stack) == 0
    def isfull(self):
        return len(self.stack) == self.data
    def append(self,item):
        if self.isfull():
            print("stack overflow")
        else:
            self.stack.append(item)
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            self.stack.pop()
    def peek(self):
        if self.isempty():
            print("the stack is empty")
        else:
            print(f"top = {self.stack[-1]}")
    def display(self):
        if self.isempty():
            print("stack is empty")
        else:
            print(self.stack)
s = stack(5)
s.append(1)
s.append(2)
s.append(3)
s.append(4)
s.append(5)
s.display()
s.pop()
s.pop()
s.peek()
s.display()




