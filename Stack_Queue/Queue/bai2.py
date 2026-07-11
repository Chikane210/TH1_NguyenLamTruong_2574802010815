# Bài 2. Hàng đợi vòng (Circular Queue)
# Cài đặt hàng đợi vòng trên mảng cố định, tận dụng lại ô trống ở đầu mảng khi rear quay
# vòng.
# Ví dụ: sức chứa 4, dùng chỉ số mod n

class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0 
    def is_full(self):
        return self.size == self.capacity
    def is_empty(self):
        return self.size == 0
    def enqueue(self, item):
        if self.is_full():
            print('Hang doi da day')
            return False
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item
        self.size += 1
        return True
    def dequeue(self):
        if self.is_empty():
            print('Hang doi rong')
            return None
        item = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item
    def display(self):
        if self.is_empty():
            print('Hang doi rong', self.queue)
            return
            
        print(f'{self.queue} | Front: {self.front}, Rear: {self.rear}, Size: {self.size}')

if __name__ == '__main__':     
    circular_queue = CircularQueue(4)
    circular_queue.enqueue(10)
    circular_queue.enqueue(20)
    circular_queue.enqueue(30)
    circular_queue.display()

    print(circular_queue.dequeue()) 
    print(circular_queue.dequeue()) 
    circular_queue.display()


    circular_queue.enqueue(40)
    circular_queue.enqueue(50) 
    circular_queue.enqueue(60) 
    circular_queue.display()

    circular_queue.enqueue(70) 