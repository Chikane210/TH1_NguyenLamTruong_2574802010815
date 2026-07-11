# Bài 4. Kiểm tra rỗng / đầy
# Với hàng đợi dung lượng cố định, báo khi rỗng (dequeue lỗi) hoặc đầy (enqueue lỗi). Đếm số
# phần tử hiện có.
# Ví dụ: dequeue khi rỗng → báo lỗi

def enqueue(queue,data):
    queue.append(data)
    
def dequeue(queue):
    return queue.pop(0)

def checking_statment(queue, max_size):
    if len(queue) > max_size:
        return 'enqueue loi'
    elif len(queue) == 0:
        return 'dequeue loi'
    
if __name__ == '__main__':
    max_size = 5
    queue = [1,2,3,4,5]
    print(f'Hang doi {queue} max size = {max_size}')
    data = int(input('enqueue data: '))
    
    enqueue(queue, data)
    print(f'Day {data} vao -> {queue}')
    print(f'mang day -> {checking_statment(queue,max_size)}')
    
    while queue:
        print(f'La {dequeue(queue)} khoi hang doi')
    print(f'mang rong -> {checking_statment(queue, max_size)}')
    
    
        