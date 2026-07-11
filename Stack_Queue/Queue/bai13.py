# Bài 13. Hàng đợi amortized O(1) từ hai ngăn xếp
# Chứng minh hàng đợi cài bằng hai ngăn xếp (Bài 6) có chi phí trung bình (amortized) O(1)
# mỗi thao tác. Phân tích bằng phương pháp kế toán (accounting).
# Ví dụ: mỗi phần tử chuyển stack tối đa 1 lần

class Queue_W_TwoStacks:
    def __init__(self):
        self.inStack = []   
        self.outStack = [] 
    def enqueue(self, data):
        self.inStack.append(data)
    def dequeue(self):
        if not self.outStack:
            while self.inStack:
                self.outStack.append(self.inStack.pop())
        if not self.outStack:
            return None
        return self.outStack.pop()
    def isEmpty(self):
        return not self.inStack and not self.outStack
    def __len__(self):
        return len(self.inStack) + len(self.outStack)

if __name__ == "__main__":
    queue = Queue_W_TwoStacks()
    for i in range(1, 6):
        queue.enqueue(i)         
    print(f'inStack: {queue.inStack}, outStack: {queue.outStack}')
    print(f'{queue.dequeue()}')       
    print(queue.dequeue())        
    
    queue.enqueue(6)             
    queue.enqueue(7)           
    while queue:
        print(f'{queue.outStack} -> pop {queue.dequeue()} -> {queue.outStack}')       
  