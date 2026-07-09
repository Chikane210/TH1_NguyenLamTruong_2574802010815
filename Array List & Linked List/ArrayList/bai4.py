# Bài 4. Tìm kiếm tuyến tính
# Trả về chỉ số đầu tiên của một giá trị (indexOf), hoặc -1 nếu không có.
# Ví dụ: [5,3,7], tìm 7 → 2

def LinearSearch(arr,element):
    n = len(arr)
    for i in range(n):
        if arr[i] == element:
            return i
    return -1

if __name__ == '__main__':
    arr = [5,3,7]
    num = 7
    index = LinearSearch(arr,num)
    print(f'find {num} -> index {index}')