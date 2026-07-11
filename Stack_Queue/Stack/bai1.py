# Bài 1. Cài đặt ngăn xếp bằng mảng
# Cài đặt một ngăn xếp với các thao tác push, pop, top, isEmpty dùng mảng. Ngăn xếp hoạt
# động theo nguyên tắc LIFO (vào sau ra trước)

def push(stack,data):
    stack.append(data)
    print(stack)
def pop(stack):
    stack.pop()
    print(stack)
def top(stack):
    print(stack[-1])
def isEmty(stack):
    print('Emty')

    
if __name__ == '__main__':
    stack = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
    data = input('push data: ')
    push(stack, data)
    pop(stack)
    top(stack)
    stack.clear()
    isEmty(stack)
    
            
        
        
        