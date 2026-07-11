# Bài 9. Chuyển trung tố sang hậu tố
# Chuyển biểu thức trung tố (infix) sang hậu tố bằng thuật toán shunting-yard với ngăn xếp
# toán tử.
# Ví dụ: 'a+b*c' → 'a b c * +'

def push(stack,data):
    stack.append(data)
    
def pop(stack):
    return stack.pop()

def infix_to_RPN(stack,data):
    output = []
    operator = {'+':1, '-':1, '*':2, '/':2}
    for d in data:
        if d not in operator:
            output.append(d)
        else:
            while stack and operator[stack[-1]] >= operator[d]:
                output.append(pop(stack))
            push(stack,d)
    while stack:
        output.append(pop(stack))
    return output     

if __name__ == '__main__':
    stack = []
    data = 'a*b+c'
    result = infix_to_RPN(stack, data)
    print(' '.join(result))