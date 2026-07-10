# Bài 6. Rolling hash & Rabin–Karp
# Dùng rolling hash để tìm một chuỗi mẫu trong văn bản (thuật toán Rabin–Karp) trong
# O(n+m) trung bình, cập nhật hash cửa sổ trong O(1).
# Ví dụ: tìm 'abc' trong 'zabcd' → vị trí 1

def rabinKarp(text, pattern):
    n = len(text)
    m = len(pattern)
    if m > n:
        return -1
    base = 256        
    mod = 101       
    h = 1
    for i in range(m - 1):
        h = (h * base) % mod
    pattern_hash = 0
    window_hash = 0
    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % mod
        window_hash = (base * window_hash + ord(text[i])) % mod
    for i in range(n - m + 1):
        if pattern_hash == window_hash:
            match = True
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break
            if match:
                return i  
        if i < n - m:
            window_hash = (base * (window_hash - ord(text[i]) * h) + ord(text[i + m])) % mod
            if window_hash < 0:
                window_hash = window_hash + mod              
    return -1  

if __name__ == '__main__':
    text_sample = 'zabcd'
    pattern_sample = 'abc'
    index = rabinKarp(text_sample, pattern_sample)
    print(f'Text sample: {text_sample}')
    print(f'Pattern sample: {pattern_sample}')
    print(f'Vi tri: {index}')