# Bài 2. Hàm băm cho chuỗi (tổng mã ký tự)
# Cài đặt hàm băm cho chuỗi bằng tổng mã ký tự rồi lấy mod m. Chỉ ra nhược điểm (các đảo
# chữ cho cùng giá trị).
# Ví dụ: 'abc' và 'cba' → cùng hash

def hash_stringSum(string, m):
    sum = ''
    for char in string:
        sum += char
    total_sum = len(sum)
    hash_value = total_sum % m
    return hash_value

if __name__ == '__main__':
    m = 100  

    hash_abc = hash_stringSum('abc', m)
    hash_cba = hash_stringSum('cba', m)

    print(f"Gia tri 'abc': {hash_abc}")
    print(f"Gia tri 'cba': {hash_cba}")