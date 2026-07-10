# Bài 12. Tổng đoạn con bằng k
# Đếm số đoạn con liên tiếp có tổng bằng k, dùng tổng tiền tố + bảng băm trong O(n).
# Ví dụ: a=[1,1,1], k=2 → 2 đoạn

# Bài 12. Tổng đoạn con bằng k
# Đếm số đoạn con liên tiếp có tổng bằng k, dùng tổng tiền tố + bảng băm trong O(n).
# Ví dụ: a=[1,1,1], k=2 -> 2 đoạn

def dem_doan_con_tongK(arr, k):
    count = {0: 1}  
    total = 0
    res = 0
    for num in arr:
        total += num
        if (total - k) in count:
            res += count[total - k]
        count[total] = count.get(total, 0) + 1
    return res

if __name__ == '__main__':
    arr = [1, 1, 1]
    k = 2
    print(f'{arr}, k={k} -> {dem_doan_con_tongK(arr, k)} đoạn')