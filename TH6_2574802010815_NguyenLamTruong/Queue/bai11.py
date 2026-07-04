# Bài 11. Giá trị lớn nhất trong cửa sổ trượt
# Cho mảng và cửa sổ kích thước k, tìm giá trị lớn nhất trong mỗi cửa sổ trượt, dùng deque
# đơn điệu đạt O(n).
# Ví dụ: a=[1,3,-1,-3,5,3], k=3 → [3,3,5,5]
from collections import deque

def max_slidingWindow(arr, k):
    queue = deque()  
    result = []  
    for i in range(len(arr)):
        if queue and queue[0] <= i - k:
            queue.popleft()      
        while queue and arr[queue[-1]] <= arr[i]:
            queue.pop()
        queue.append(i)
        if i >= k - 1:
            result.append(arr[queue[0]])   
    return result

if __name__ == '__main__':
    try:
        while True:
            arr = [int(x) for x in input().split()]
            k = int(input('k: '))
            if arr: 
                max_sliding_window = max_slidingWindow(arr, k)
                print(f'{arr}, k={k} -> {max_sliding_window}')
                break
            print('mang rong')
    except ValueError:
        print('nhap so nguyen')            