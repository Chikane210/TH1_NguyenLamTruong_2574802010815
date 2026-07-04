# Bài 3. Mô phỏng dãy thao tác
# Cho dãy lệnh enqueue x và dequeue. Thực hiện và in giá trị mỗi lần dequeue cùng trạng thái
# cuối.
# Ví dụ: enq 5, enq 7, deq → in 5

class QueueStatment():
    def __init__(self):
        self.queue = []
    def enqueue(self, data):
        self.queue.append(data)
    def dequeue(self):
        return self.queue.pop(0)
    
if __name__ == '__main__':
    queue_statment = QueueStatment()
    data = [5,6,7]
    for d in data:
        queue_statment.enqueue(d)
    while queue_statment.queue:
        dequeue = queue_statment.dequeue()
        print(f'{queue_statment.queue} -> Lay ra {dequeue}')
        
    