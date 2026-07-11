# Bài 6. Cài đặt hàng đợi bằng hai ngăn xếp
# Dùng hai ngăn xếp (in-stack và out-stack) để mô phỏng hàng đợi.
# Ví dụ: đẩy vào in, đổ sang out khi dequeue

def dequeue(queue,data):
    queue.append(data)
    
def enqueue(inStack, outStack):
    while len(inStack) > 1:
        outStack.append(inStack.pop())
    outStack.reverse()
    return outStack
    
if __name__ == '__main__':
    inStack = []
    outStack = []
    data = ['data science', 'data analytics', 'data structures and algorithms', 'big data', 'learning data analytics']
    for d in data:
        dequeue(inStack, d)
    print(inStack)
    print(enqueue(inStack, outStack))
    