# Bài 6. Tự động mở rộng dung lượng
# Khi mảng đầy, cấp phát mảng mới gấp đôi dung lượng và sao chép phần tử sang. Cài đặt cơ
# chế resizing này.
# Ví dụ: đầy ở cap 4 → cấp phát cap 8

def auto_expandSize(arr, size):
    n = len(arr)
    if n == size:
        size = n*2
        new_arr = [''] * size
        new_arr = arr + new_arr[n::]
        return new_arr, size
    return arr, size
    
if __name__ == '__main__':
    arr = [1,2,3]
    size = 4
    print('Mang con trong')
    copy_arr, cap = auto_expandSize(arr,size)
    print(copy_arr)
    print('-'*30)
    print('Mang day')
    arr.append(4)
    copy_arr, cap = auto_expandSize(arr,size)
    print(copy_arr)
    print(f'Day o {size} -> cap phat cap {cap}')
    
    
    