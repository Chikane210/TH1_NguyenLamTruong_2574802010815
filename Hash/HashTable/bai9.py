# Bài 9. Two Sum dùng hash
# Tìm hai chỉ số có a[i] + a[j] = target trong O(n) bằng bảng băm lưu phần bù.
# Ví dụ: a=[2,7,11], target=9 → (0,1)

# Bài 9. Two Sum dùng hash
# Tìm hai chỉ số có a[i] + a[j] = target trong O(n) bằng bảng băm lưu phần bù.
# Ví dụ: a=[2,7,11], target=9 -> (0,1)

def two_sum(arr, target):
    seen = {}  
    for i, num in enumerate(arr):
        phan_bu = target - num
        if phan_bu in seen:
            return seen[phan_bu], i
        seen[num] = i
    return None

if __name__ == '__main__':
    arr = [2, 7, 11]
    target = 9
    print(f'{arr}, target={target} -> {two_sum(arr, target)}')