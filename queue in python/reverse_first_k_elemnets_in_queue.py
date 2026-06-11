from collections import deque
def rq(q,k):
    stack = []

    for _ in range(k):
        stack.append(q.popleft())
    while stack:
        q.append(stack.pop())
    for _ in range(len(q) - k):
        q.append(q.popleft())
    return q
q = deque([1,2,3,4,5,6,7])
k = 4
result = rq(q,k)
print(result)
