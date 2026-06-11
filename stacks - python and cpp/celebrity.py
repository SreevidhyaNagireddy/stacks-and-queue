def celeb(M,n):
    stack = []

    for i in range(n):
        stack.append(i)
    
    while len(stack)>1:
        a = stack.pop()
        b = stack.pop()

        if M[a][b] == 1:
            stack.append(b)
        else:
            stack.append(a)
    c = stack.pop()  
    for i in range(n):
        if i != c:
            if M[c][i] == 1 or M[i][c] == 0:
                return -1
    return c
M = [
 [0, 1, 1],
 [0, 0, 1],
 [0, 0, 0]
]

print(celeb(M, 3))