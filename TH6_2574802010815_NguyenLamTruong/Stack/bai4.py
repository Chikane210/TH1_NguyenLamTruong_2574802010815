# Bài 4. Phát hiện underflow / overflow
# Với ngăn xếp dung lượng cố định, báo lỗi khi pop lúc rỗng (underflow) hoặc push lúc đầy
# (overflow).
# Ví dụ: pop khi rỗng → báo lỗi underflow

maxsize = 4
def overflow(stack, data):
    n = len(stack)
    if n >= maxsize:
        print('Overflow error')
        return None
    stack.append(data)
            
def underflow(stack):
    n = len(stack)
    if n == 0:
        print('Underflow error')
        return None
    p = stack.pop()
    
if __name__ == '__main__':
    stack = []
    underflow(stack)
    for i in range(0,4):
        overflow(stack,i)
    print(stack)
    overflow(stack,5)
