# Bài 8. Tính biểu thức hậu tố (RPN)
# Tính giá trị một biểu thức ở dạng hậu tố (Reverse Polish Notation) dùng ngăn xếp.
# Ví dụ: '3 4 + 2 *' → 14

def push(stack,data):
    stack.append(data)
    
def pop(stack):
    return stack.pop()

def RPN(stack,data):
    if data.isdigit():
        push(stack,int(data))
    else:
        a = pop(stack)
        b = pop(stack)
        if data == '+':
            value = a + b
        elif data == '-':
            value = a - b
        elif data == '*':
            value = a * b
        elif data == '/':
            value = a / b
        push(stack, data=value)
    return stack[-1]

if __name__ == '__main__':
    stack = []
    data = '4 3 + 2 *'
    for d in data.split(' '):
        result = RPN(stack,d)
    print(f'{data} -> {result}')