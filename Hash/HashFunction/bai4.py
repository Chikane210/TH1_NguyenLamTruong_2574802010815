# Bài 4. Đếm va chạm của một hàm băm
# Cho một tập khóa và một hàm băm, đếm số va chạm (số cặp khóa cùng bucket) để đánh
# giá chất lượng phân bố.
# Ví dụ: ít va chạm → hàm băm tốt

def countCollisions(keys_list, hash_function, m):
    buckets = [[] for i in range(m)]
    for key in keys_list:
        hash_value = hash_function(key, m)
        buckets[hash_value].append(key)
    total_collisions = 0
    for bucket in buckets:
        k = len(bucket)
        if k > 1:
            collisions_in_bucket = (k * (k - 1)) // 2
            total_collisions += collisions_in_bucket
    return total_collisions

def hashPolynomial(string, m, p=31):
    hash_value = 0
    for char in string:
        hash_value = (hash_value * p + ord(char)) % m
    return hash_value

if __name__ == '__main__':
    dataset = ['abc', 'cba', 'bac', 'silent', 'listen', 'tokyo', 'kyoto', 'cat', 'act']
    m = 10

    collisions_poly = countCollisions(dataset, hashPolynomial, m)
    print(f'Hash polynomial: {collisions_poly}')