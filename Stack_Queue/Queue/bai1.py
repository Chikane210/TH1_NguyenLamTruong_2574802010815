# Cài đặt hàng đợi với enqueue, dequeue, front, isEmpty. Hàng đợi theo nguyên tắc FIFO
# (vào trước ra trước).
# Ví dụ: enqueue 1,2,3 rồi dequeue → trả về 1

class Queue():
    def __init__(self):
        self.queue = []
    def enqueue(self, data):
        self.queue.append(data)
    def dequeue(self):
        return self.queue.pop(0)
    def front(self):
        if not self.queue:
            return None
        index = self.queue.index(self.queue[0])
        return index
    def isEmpty(self):
        if not self.queue:
            print( 'Empty')
        else:
            print('Not Empty')
    
if __name__ == '__main__':
    queue = Queue()
    data = [1,2,3]
    for d in data:
        queue.enqueue(d)
    dequeue = queue.dequeue()
    print(f'Xoa ptu dau tien: {data} -> {dequeue}')
    print(queue.queue)
    front = queue.front()
    print(f'Lay chi so cua phan tu o dau: {front} ')
    print(f'Kiem tra hang doi rong')
    queue.isEmpty()
    while queue.queue:
        print(f'Lay ra phan tu: {queue.dequeue()} -> {queue.queue}')
    queue.isEmpty()

