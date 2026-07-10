# Bài 8. So sánh chất lượng phân bố
# So sánh hai hàm băm trên cùng tập khóa bằng cách đếm số phần tử mỗi bucket và tính độ
# lệch (ví dụ thống kê chi-square). Kết luận hàm nào đều hơn.
# Ví dụ: phân bố đều → các bucket cân bằng

import random
def hash_stringSum(string, m):
    total_sum = 0
    for char in string:
        total_sum += ord(char)  
    hash_value = total_sum % m
    return hash_value

def polynomialRollingHash(string, p=31, m=10**9 + 7):
    hash_value = 0
    for char in string:
        hash_value = (hash_value * p + ord(char)) % m  
    return hash_value

def evaluate_distribution(dataset, hash_func, num_buckets):
    buckets = [0] * num_buckets
    for key in dataset:
        h_val = hash_func(key, num_buckets)
        bucket_idx = abs(h_val) % num_buckets
        buckets[bucket_idx] += 1
    n = len(dataset)
    sl = n / num_buckets  
    chi_square = 0.0
    for i in buckets:
        chi_square += ((i - sl) ** 2) / sl
    return chi_square, buckets

if __name__ == '__main__':
    words = [''.join(random.choices('abcdefg', k=4)) for i in range(10000)]
    num = 50  
    chi_2, buckets_2 = evaluate_distribution(words, hash_stringSum, num)
    chi_3, buckets_3 = evaluate_distribution(words, lambda s, m: polynomialRollingHash(s), num)

    print(f'Mau thu: {len(words)} | So luong bucket: {num}')
    print(f'Hash String Sum: {chi_2}')
    print(f'10 bucket đầu: {buckets_2[:10]}')
    print(f'Pollynomial Rolling Hash: {chi_3:}')
    print(f'10 bucket dau: {buckets_3[:10]}')
    if chi_3 < chi_2:
        print('Pollynomial Rolling Hash tot hon Hash String Sum ')
    elif chi_2 < chi_3:
        print('Hash String Sum tot hon Pollynomial Rolling Hash')
    else:
        print('Hai ham tot tuong duong')