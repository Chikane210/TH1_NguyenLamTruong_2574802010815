# Bài 12. Loại bỏ trùng lặp giữ thứ tự
# Loại bỏ các phần tử lặp, giữ lần xuất hiện đầu tiên theo đúng thứ tự. So sánh cách O(n²) và
# cách O(n) dùng tập băm.
# Ví dụ: [3,1,3,2,1] → [3,1,2]
from time import time
from random import randint, choices

def delete_DuplicateOrder(arr):
    res = []
    start = time()
    for i in arr:
        if i not in res:
            res.append(i)
    end = time()
    total_time = end - start
    return res, total_time

def delete_DuplicateOrder_On(arr):
    seen = set()
    res = []
    start = time()
    for x in arr:
        if x not in seen:       
            seen.add(x)
            res.append(x)
    end = time()
    total_time = end - start
    return res, total_time

if __name__ == '__main__':
    arr = [1,2,3,4,5]
    arr_random = choices(arr, k=1000000)
    res_On2, time_On2 = delete_DuplicateOrder(arr_random)
    res_On, time_On = delete_DuplicateOrder_On(arr_random)
    
    print(f'O(n^2): {res_On2} - {time_On2}')
    print(f'O(n): {res_On} - {time_On}')
            