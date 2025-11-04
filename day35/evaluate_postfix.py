"""
Day 35: Evaluate Postfix Expression
Program: Evaluate postfix expression using stack
"""

def evaluate_postfix(expression):
    stack = []
    
    for char in expression:
        if char.isdigit():
            stack.append(int(char))
        else:
            b = stack.pop()
            a = stack.pop()
            
            if char == '+':
                stack.append(a + b)
            elif char == '-':
                stack.append(a - b)
            elif char == '*':
                stack.append(a * b)
            elif char == '/':
                stack.append(a / b)
    
    return stack.pop()

if __name__ == "__main__":
    expr = "231*+9-"
    print(f"Postfix: {expr}")
    print(f"Result: {evaluate_postfix(expr)}")

