# # Bài 8. Hàng đợi hai đầu (Deque)
# # Cài đặt deque cho phép thêm/xóa ở cả hai đầu: pushFront, pushBack, popFront, popBack.
# # Ví dụ: pushFront 1, pushBack 2 → [1,2]
from collections import deque

myQueue = deque([1,2,3])
print(myQueue)

myQueue.appendleft(0)
print(f'pushfront -> {list(myQueue)}')

myQueue.append(4)
print(f'pushBack -> {list(myQueue)}')

myQueue.popleft()
print(f'popFront -> {list(myQueue)}')

myQueue.pop()
print(f'popBack -> {list(myQueue)}')

    
    