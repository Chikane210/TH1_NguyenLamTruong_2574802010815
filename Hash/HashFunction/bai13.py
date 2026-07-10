# Bài 13. Rolling hash 2 chiều
# Mở rộng rolling hash để tìm một ma trận con trong ma trận lớn (2D pattern matching), kết
# hợp hash theo hàng và theo cột.
# Ví dụ: tìm khối p×q trong ma trận m×n

def get_matrix_hash(matrix, p, q, c1, c2, mod):
    total_hash = 0
    for i in range(p):
        row_hash = 0
        for j in range(q):
            row_hash = (row_hash * c1 + matrix[i][j]) % mod
        total_hash = (total_hash * c2 + row_hash) % mod
    return total_hash

def rabiKarp2D(T, P):
    m, n = len(T), len(T[0])
    p, q = len(P), len(P[0])
    if p > m or q > n:
        return -1
    c1 = 31   
    c2 = 37  
    mod = 10**9 + 7
    pattern_hash = get_matrix_hash(P, p, q, c1, c2, mod)
    power_c1 = 1
    for i in range(q - 1):
        power_c1 = (power_c1 * c1) % mod
    power_c2 = 1
    for i in range(p - 1):
        power_c2 = (power_c2 * c2) % mod
    H_row = [[0] * (n - q + 1) for i in range(m)]
    for i in range(m):
        current_hash = 0
        for j in range(q):
            current_hash = (current_hash * c1 + T[i][j]) % mod
        H_row[i][0] = current_hash
        for j in range(1, n - q + 1):
            current_hash = (c1 * (current_hash - T[i][j - 1] * power_c1) + T[i][j + q - 1]) % mod
            H_row[i][j] = (current_hash + mod) % mod
    for j in range(n - q + 1):
        current_block_hash = 0
        for i in range(p):
            current_block_hash = (current_block_hash * c2 + H_row[i][j]) % mod
        if current_block_hash == pattern_hash:
            return (0, j)
        for i in range(1, m - p + 1):
            current_block_hash = (c2 * (current_block_hash - H_row[i - 1][j] * power_c2) + H_row[i + p - 1][j]) % mod
            current_block_hash = (current_block_hash + mod) % mod
            if current_block_hash == pattern_hash:
                return (i, j)    
    return -1  

if __name__ == '__main__':
    T = [
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 0],
        [2, 3, 4, 1, 2],
        [5, 6, 7, 3, 4],
        [9, 0, 1, 2, 5]
    ]
    P = [
        [1, 2],
        [3, 4]
    ] 
    result = rabiKarp2D(T, P)
    print(f'Tìm thấy ma trận mẫu tại tọa độ hàng, cột: {result}')
    
    