# Bài 11. Hàm băm độc lập thứ tự
# Thiết kế hàm băm cho một tập hợp (hoặc multiset) sao cho kết quả không phụ thuộc thứ
# tự phần tử (ví dụ cộng/XOR các hash thành phần).
# Ví dụ: hash({1,2,3}) = hash({3,1,2})

def hash_setIndependent(s, m):
    total_hash = 0
    for element in s:
        element_hash = hash(element)       
        total_hash = (total_hash + element_hash) % m
    return total_hash

if __name__ == '__main__':
    m = 10**9 + 7
    set_A = [1, 2, 3, 'DSA']
    set_B = ['DSA', 3, 1, 2]
    set_C = [2, 1, 'DSA', 3]
    hash_A = hash_setIndependent(set_A,m)
    hash_B = hash_setIndependent(set_B,m)
    hash_C = hash_setIndependent(set_C,m) 
    print('--- DOC LAP ---')
    print(f'Hash A: {hash_A}')
    print(f'Hash B: {hash_B}')
    print(f'Hash C: {hash_C}') 
    print('--- DA TAP HOP ---')
    set_D = [1, 1, 2]
    set_E = [1, 2, 2]
    hash_D = hash_setIndependent(set_D, m)
    hash_E = hash_setIndependent(set_E, m)
    print(f'Hash {set_D}: {hash_D}')
    print(f'Hash {set_E}: {hash_E}')
