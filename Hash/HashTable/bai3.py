# Bài 3. Đếm tần suất
# Dùng bảng băm đếm số lần xuất hiện của mỗi phần tử trong một mảng.
# Ví dụ: [a,b,a,c,a] → {a:3, b:1, c:1}

def dem_tan_suat(arr):
    res= {}
    for i in arr:
        if i in res:
            res[i] = res[i] + 1
        else:
            res[i] = 1
    return res

if __name__ == '__main__':
    arr = ['a','b','a','c','a']
    print(f'{arr} -> {dem_tan_suat(arr)}')