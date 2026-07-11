# Bài 15. Sắp xếp một ngăn xếp
# Sắp xếp các phần tử của một ngăn xếp (lớn nhất ở đỉnh) chỉ dùng thêm một ngăn xếp
# phụ và các thao tác stack cơ bản (không dùng mảng/đệ quy ngoài).
# Ví dụ: [3,1,2] → [3,2,1] (đỉnh là 1

def push(stack, data):
    stack.append(data)
    
def pop(stack):
    return stack.pop()

def peek(stack):
    return stack[-1] if stack else None

def is_empty(stack):
    return len(stack) == 0

def sortStack(input_stack):
    temp_stack = []
    while not is_empty(input_stack):
        current = pop(input_stack)
        
        while not is_empty(temp_stack) and peek(temp_stack) < current:
            push(input_stack, pop(temp_stack))
        push(temp_stack, current)
    while not is_empty(temp_stack):
        push(input_stack, pop(temp_stack))

if __name__ == '__main__':
    stack = [3,1,2]

    print(f'Stack ban dau: {stack}')
    sortStack(stack)
    print(f'Stack sau khi sap xep: {stack}')
