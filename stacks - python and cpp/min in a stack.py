class solution:
    def __init__(self):
        self.stack = []
        self.ele = None
    def push(self,x):
        if not self.stack:
            self.stack.append(x)
            self.ele = x
        elif x>= self.ele:
            self.stack.append(x)
        else:
            self.stack.append(2*x - self.ele)
            self.ele = x
    def pop(self):
        if not self.ele:
            return None
        top = self.stack.pop()
        if top < self.ele:
            self.ele = 2*self.ele - top
    def top(self):
        if not self.stack:
            return None
        top = self.stack[-1]
        if top >= self.ele:
            return top
        else:
            return self.ele
    def getmin(self):
        return self.ele
s = solution()
s.push(5)
s.push(2)
s.push(3)
s.push(1)
print(s.getmin())  
s.pop()
print(s.getmin())  
print(s.top()) 

