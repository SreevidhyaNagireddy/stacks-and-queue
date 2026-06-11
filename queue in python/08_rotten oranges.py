from collections import deque

def rotten(grid):
    r , c = len(grid),len(grid[0])
    queue = deque()
    fresh = 0

    for i in range(r):
        for j in range(c):
            if grid[i][j] == 2:
                queue.append((i,j))
            elif grid[i][j] == 1:
                fresh +=1
    
    if fresh == 0:
        return 0
    time = 0 
    directions = [(-1,0),(1,0),(0,-1),[0,1]]
    while queue:
        s = len(queue)
        changes = False

        for _ in range(s):
            x,y =queue.popleft()

            for dx,dy in directions:
                nx , ny = x+dx, y+dy

                if 0<=nx<r and 0<=ny<c and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    queue.append((nx,ny))
                    fresh -=1
                    changes = True
        if changes:
            time +=1
    return time if fresh == 0 else -1
grid = [
    [2,1,1],
    [1,1,0],
    [0,1,1]
]

print(rotten(grid))  

