# Bài 4. Hai mảng có phần tử chung
# Cho hai mảng, kiểm tra (và liệt kê) các phần tử xuất hiện ở cả hai, dùng tập băm O(n).
# Ví dụ: [1,2,3] và [2,3,4] → {2,3}

def phan_tu_chung(arr1, arr2):
    s1 = set(arr1)
    res = set()
    for i in arr2:
        if i in s1:
            res.add(i)
    return res

if __name__ == '__main__':
    arr1 = [1,2,3]
    arr2 = [2,3,4]
    print(f'{arr1} & {arr2} -> {phan_tu_chung(arr1, arr2)}')