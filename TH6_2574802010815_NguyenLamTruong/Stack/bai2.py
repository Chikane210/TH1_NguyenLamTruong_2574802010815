# Bài 2. Đảo ngược chuỗi dùng ngăn xếp
# Dùng ngăn xếp để đảo ngược một chuỗi hoặc một mảng.
# Ví dụ: 'abc' → 'cba'
def push(stack, data):
    for str in data:
        stack.append(str)
    return stack
def pop(stack):
    p =stack.pop()
    return p
def reverse_string(stack):
    n = len(stack)
    reverse_str = ''
    for i in range(n):
        reverse_str += pop(stack)
    return reverse_str
    
if __name__ =='__main__':
    while True:
        s = input()
        stack = []
        if s != '':
            stack = push(stack,s)
            print(reverse_string(stack))
            break
            