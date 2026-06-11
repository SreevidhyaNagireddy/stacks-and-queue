class node:
    def __init__(self,data):
        self.data = data
        self.next = None
class stack:
    def __init__(self):
        self.top = None
    def isempty(self):
        return self.top is None
    def push(self,data):
        newnode = node(data)
        newnode.next = self.top
        self.top = newnode
        print(f"{data} ")

    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            popped = self.top.data
            self.top = self.top.next
            print(f"{popped}")
            return popped
    def peek(self):
        if self.isempty():
            print("stack is empty")
        return self.top.data
    def display(self):
        if self.isempty():
            print("stack is empty")
            return
        temp = self.top
        while temp:
            print(temp.data,end = "->" if temp.next else " \n")
            temp = temp.next
s = stack()
s.push(1)
s.push(2)
s.push(3)
s.push(4)
s.push(5)
s.push(6)
s.display()
s.peek()
s.pop()
s.pop()
s.display()


