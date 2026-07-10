# Bài 3. Hàm băm đa thức (polynomial)
# Cài đặt polynomial rolling hash: h = (s[0]·p^(n-1) + ... + s[n-1]) mod m. Giải thích
# vai trò của p và m.
# Ví dụ: p=31, m lớn nguyên tố

def polynomialRollingHash(string, p=31, m=10**9 + 7):
    hash_value = 0
    for char in string:
        hash_value = (hash_value * p + ord(char)) % m  
    return hash_value

if __name__ == '__main__':
    p = 31
    m = 1000000007  

    hash_abc = polynomialRollingHash('abc', p, m)
    hash_cba = polynomialRollingHash('cba', p, m)

    print(f"Gia tri 'abc': {hash_abc}")
    print(f"Gia tri 'cba': {hash_cba}")
    
# Vai trò của p: tạo trọng số theo vị trí cho ký tự, giúp phân biệt các từ đảo chữ (như 'abc' và 'cba') 
# bằng cách cho ký tự đứng trước có "sức nặng" lớn hơn ký tự đứng sau
# Vai trò của m: ep kết quả băm luôn nằm trong khoảng [0...m-1] (tương ứng với kích thước bảng băm) và giảm xung đột