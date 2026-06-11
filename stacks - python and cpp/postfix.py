def check(exp:str)->float:
    stack = []
    operators = {
        '+':lambda a,b : a+b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b if b != 0 else float('inf'),  # Avoid division by zero
        '^': lambda a, b: a ** b
    }
    tokens = exp.split()
    
    for token in tokens:
        if token in operators:
            if len(stack)<2:
                raise ValueError("invalid")
            b = stack.pop()
            a = stack.pop()
            result = operators[token](a,b)
            stack.append(result)
        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError("invalid 2")
    if len(stack) != 1:
        raise ValueError("invalid 3")
    return stack[0]
exp = "2 3 1 * + 9 -"
print(check(exp))