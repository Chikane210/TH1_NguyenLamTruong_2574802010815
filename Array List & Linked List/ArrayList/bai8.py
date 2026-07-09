# Bài 8. Xóa các phần tử thỏa điều kiện
# Xóa tại chỗ mọi phần tử thỏa một điều kiện (removeIf) và giữ nguyên thứ tự các phần tử còn
# lại, trong O(n) (kỹ thuật hai con trỏ đọc/ghi).
# Ví dụ: [1,2,3,4] xóa số chẵn → [1,3]

def removeIf(arr):
    write = 0
    for read in range(len(arr)):
        if arr[read] % 2 != 0:
            arr[write] = arr[read]
            write +=1
    del arr[:write]
    return arr

if __name__ == '__main__':
    arr_nums = [1, 2, 3, 4]
    print(f'{arr_nums} xoa so chan -> {removeIf(arr_nums)} ')
