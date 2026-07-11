# Bài 5. Tìm front và rear
# In phần tử đầu (front) và cuối (rear) hiện tại mà không xóa chúng.
# Ví dụ: queue [4,5,6] → front=4, rear=6

def findFront_Rear(queue):
    front = queue[0]
    rear = queue[-1]
    return front, rear

if __name__ == '__main__':
    queue = [4,5,6]
    front, rear = findFront_Rear(queue)
    
    print(f'Queue truoc khi lay {queue}')
    print(f'queue {queue} -> front = {front}, rear = {rear}')
    print(f'Queue sau khi lay {queue}')