# Bài 9. Đảo ngược tại chỗ
# Đảo ngược thứ tự các phần tử tại chỗ dùng hai con trỏ hai đầu, O(n) thời gian, O(1) bộ nhớ.
# Ví dụ: [1,2,3,4] → [4,3,2,1]

def reverseInplace(arr):
    n = len(arr)
    start = 0
    end = n-1
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -=1
    return arr

if __name__ == '__main__':
    arr = [1,2,3,4]
    print(reverseInplace(arr))