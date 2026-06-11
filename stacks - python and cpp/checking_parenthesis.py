def check(s:str)->bool:
    stack = []
    pairs = {')':'(','}':'{',']':'['}

    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack:
                return False
            else:
                stack.pop()
        else:
            print("stack not exist")
    return not stack
s = print(check("{[()]}"))