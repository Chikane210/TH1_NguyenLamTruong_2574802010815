# Bài 2. Thêm / xóa ở cuối
# Cài đặt append (thêm cuối) và popBack (xóa cuối). Cả hai chạy O(1) (chưa tính mở rộng).
# Ví dụ: [1,2,3] popBack → [1,2], trả về 3

def append_elements(arr,element):
    arr.append(element)
    
def popBack(arr):
    return arr.pop()

if __name__ == '__main__':
    arr = [1,2]
    num = 3
    append_elements(arr,num)
    print(arr)
    print(f'popBack -> {popBack(arr)}') 