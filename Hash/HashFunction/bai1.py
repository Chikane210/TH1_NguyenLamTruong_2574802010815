# Bài 1. Hàm băm modulo cho số nguyên
# Cài đặt hàm băm đơn giản h(k) = k mod m. Tính chỉ số bucket cho một tập khóa và quan sát
# phân bố.
# Ví dụ: k=37, m=10 → 7

def h(k, m):
    return k % m

if __name__ == '__main__':
    bucket = [37, 12, 45, 7, 22, 89, 3, 56, 100, 17, 68, 29, 91, 4, 50]
    m = 10
    for num in bucket:
        print(f'k={num}, m={m} -> {h(num,m)}')