# Bài 11. Xoay mảng k vị trí
# Xoay danh sách sang phải k vị trí tại chỗ. Gợi ý: kỹ thuật đảo ba lần (reverse).
# Ví dụ: [1,2,3,4,5], k=2 → [4,5,1,2,3]

def reverse(arr, start, end ):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -=1

def rotate_to_right(arr,k):
    n = len(arr)
    reverse(arr, 0, n-1 )
    print(arr)
    reverse(arr, 0, k-1)
    print(arr)
    reverse(arr, k, n-1)
    print(arr)
    
if __name__ == '__main__':
    arr = [1,2,3,4,5]
    k = 2
    rotate_to_right(arr,k)