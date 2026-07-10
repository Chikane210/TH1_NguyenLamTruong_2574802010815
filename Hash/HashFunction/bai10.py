# Bài 10. Phương pháp nhân (multiplication method)
# Cài đặt hàm băm theo phương pháp nhân: h(k) = floor(m · (k·A mod 1)) với 0<A<1.
# So sánh với phương pháp chia.
# Ví dụ: A ≈ 0.618 (tỉ lệ vàng)

import math
def hash_division(key, m):
    return abs(key) % m
def hash_multiplication(key, m):
    a = 0.6180339887
    val = abs(key) * a
    fractional_part = val % 1.0
    hash_value = math.floor(m * fractional_part)
    return hash_value

if __name__ == '__main__':
    m = 16  
    test_keys = [61, 62, 63, 64, 65, 1000, 1001]
    print(f'Hash table size = {m}')
    for k in test_keys:
        h_div = hash_division(k, m)
        h_mul = hash_multiplication(k, m)
        print(f'Khoa k: {k} | Division: {h_div} | Multiplication: {h_mul}')