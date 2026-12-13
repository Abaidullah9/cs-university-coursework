import re
precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
def apply_operator(op, a, b):
    if op == '+': return a + b
    elif op == '-': return a - b
    elif op == '*': return a * b
    elif op == '/': return a / b
def tokenize(expression):
    expression = expression.replace('[', '(').replace(']', ')')
    expression = expression.replace('{', '(').replace('}', ')')
    tokens = re.findall(r'\d+\.\d+|\d+|[+\-*/()]', expression)
    return tokens
def evaluate_infix(expr):
    tokens = tokenize(expr)
    values, ops = [], []
    print(f"\nExpression: \"{expr}\"")
    for token in tokens:
        print(f"Token: {token}")
        if token.isnumeric() or re.match(r'\d+\.\d+', token):
            values.append(float(token) if '.' in token else int(token))
        elif token == '(':
            ops.append(token)
        elif token == ')':
            while ops and ops[-1] != '(':
                op = ops.pop()
                b, a = values.pop(), values.pop()
                result = apply_operator(op, a, b)
                print(f"Applied operator: {op}\nLeft: {a} Right: {b} Result: {result}")
                values.append(result)
            ops.pop()
        elif token in precedence:
            while ops and ops[-1] in precedence and precedence[ops[-1]] >= precedence[token]:
                op = ops.pop()
                b, a = values.pop(), values.pop()
                result = apply_operator(op, a, b)
                print(f"Applied operator: {op}\nLeft: {a} Right: {b} Result: {result}")
                values.append(result)
            ops.append(token)
    while ops:
        op = ops.pop()
        b, a = values.pop(), values.pop()
        result = apply_operator(op, a, b)
        print(f"Applied operator: {op}\nLeft: {a} Right: {b} Result: {result}")
        values.append(result)
    print(f"Result: {values[0]}")
def evaluate_postfix(expr):
    tokens = expr.replace('[', '').replace(']', '').split()
    stack = []
    print(f"\nExpression: \"{expr}\"")
    for token in tokens:
        print(f"Token: {token}")
        if token.replace('.', '', 1).isdigit():
            stack.append(float(token) if '.' in token else int(token))
        elif token in '+-*/':
            b, a = stack.pop(), stack.pop()
            result = apply_operator(token, a, b)
            print(f"Applied operator: {token}\nLeft: {a} Right: {b} Result: {result}")
            stack.append(result)
    print(f"Result: {stack[0]}")
def evaluate_prefix(expr):
    tokens = expr.replace('[', '').replace(']', '').split()[::-1]
    stack = []
    print(f"\nExpression: \"{expr}\"")
    for token in tokens:
        print(f"Token: {token}")
        if token.replace('.', '', 1).isdigit():
            stack.append(float(token) if '.' in token else int(token))
        elif token in '+-*/':
            a, b = stack.pop(), stack.pop()
            result = apply_operator(token, a, b)
            print(f"Applied operator: {token}\nLeft: {a} Right: {b} Result: {result}")
            stack.append(result)
    print(f"Result: {stack[0]}")
evaluate_infix("3 * (2 + 4) - [5 - 2]")
evaluate_postfix("2 3 4 + * 5 2 - [] -")
evaluate_prefix("- * 3 + 2 4 - [] 5 2")
