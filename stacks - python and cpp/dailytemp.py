def check(m):
    stack = []
    n = len(m)
    ans = [0]*n

    for i in range(n):
        while stack and m[i]>m[stack[-1]]:
            prev = stack.pop()
            ans[prev] = i - prev
        stack.append(i)
    return ans
m = [66,45,28,98,46,34,100]
print(check(m))
