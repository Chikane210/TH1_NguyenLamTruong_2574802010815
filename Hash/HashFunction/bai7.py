# Bài 7. Hàm băm cho cặp / tuple
# Thiết kế hàm băm cho cặp (a, b) hoặc tuple, kết hợp hash thành phần sao cho ít va chạm (ví
# dụ kiểu hash_combine).
# Ví dụ: h(a,b) = h(a)*C ^ h(b)

def hash_combine(seed, value):
    h_val = hash(value)
    multi = 31      
    mod = 10**9 + 7   
    new_seed = (seed * multi + h_val) % mod
    return new_seed

def hash_pair(a, b):
    seed = hash(a)         
    return hash_combine(seed, b)  

def hash_tuple(tup):
    if not tup:
        return 0
    seed = hash(tup[0])
    for i in range(1, len(tup)):
        seed = hash_combine(seed, tup[i])
    return seed

if __name__ == '__main__':
    hash_1_2 = hash_pair(1, 2)
    hash_2_1 = hash_pair(2, 1)

    print(f'Hash (1, 2): {hash_1_2}')
    print(f'Hash (2, 1): {hash_2_1}')

    my_tuple = ('DSA', 2026, True)
    print(f'Hash của tuple {my_tuple}: {hash_tuple(my_tuple)}')