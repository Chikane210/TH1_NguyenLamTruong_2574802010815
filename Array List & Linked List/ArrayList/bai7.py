# Bài 7. Phân tích amortized của append
# Chứng minh thao tác append có chi phí trung bình (amortized) O(1) dù thỉnh thoảng phải
# sao chép O(n) khi mở rộng.
# Ví dụ: n lần append → tổng O(n) thao tác

# Chứng minh amortized O(1) cho append (dynamic array với chiến lược tăng gấp đôi)

def dynamic_array(n, growth_factor=2, reszie=False):
    capacity = 1
    size = 0
    arr = [None] * capacity
    total_cost = 0
    resize_arr = []
    for i in range(1, n + 1):
        if size == capacity:
            new_capacity = capacity * growth_factor
            copy_cost = capacity          
            new_arr = [None] * new_capacity
            for j in range(size):
                new_arr[j] = arr[j]
            arr = new_arr
            capacity = new_capacity
            total_cost += copy_cost
            resize_arr.append((i, new_capacity, copy_cost))
            if reszie:
                print(f'Truoc append lan thu {i}: capacity -> {new_capacity}')
                print(f'chi phi  = {copy_cost}')
        arr[size] = i
        size += 1
        total_cost += 1              
    return total_cost, resize_arr


total, events = dynamic_array(20, reszie=True)
print(f'Tong chi phi: {total}')
print(f'Chi phi trung binh: {total/20}')

for n in [10, 100, 1000, 10000, 100000, 1000000, 5000000]:
    total, events = dynamic_array(n)
    print(n, total, total/n, len(events))
