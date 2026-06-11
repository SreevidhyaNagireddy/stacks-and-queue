def check(s:str)->str:
    stack = []
    result = ""
    for char in s:
        stack.append(char)
    while stack:
        result += stack.pop()
    return result
s = "hello"
print(check(s))    