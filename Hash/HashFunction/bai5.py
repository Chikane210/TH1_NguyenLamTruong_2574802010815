# Bài 5. Vì sao chọn m là số nguyên tố
# Giải thích và minh họa bằng thực nghiệm vì sao chọn kích thước bảng m là số nguyên tố
# (và tránh lũy thừa của 2) giúp phân bố đều hơn với một số hàm băm.
# Ví dụ: so phân bố khi m=16 vs m=17

def simulateDistribution(keys, m):
    bucket_counts = [0] * m
    for key in keys:
        index = key % m
        bucket_counts[index] += 1
    return bucket_counts

if __name__ == '__main__':
    dataset = [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60]
    m1 = 16
    dist_16 = simulateDistribution(dataset, m1)
    
    m2 = 17
    dist_17 = simulateDistribution(dataset, m2)
    print('--- m = 16 ---')
    slots_used_16 = 0
    for i in range(m1):
        if dist_16[i] > 0:
            slots_used_16 += 1
        print(f'Bucket {i}: {dist_16[i]} ({dist_16[i]})')
    print(f'Bucket su dung: {slots_used_16}|{m1}')
    print()     
    print(f'--- m = 17 ---')
    slots_used_17 = 0
    for i in range(m2):
        if dist_17[i] > 0:
            slots_used_17 += 1
        print(f'Bucket {i}: {dist_17[i]} ({dist_17[i]})')
    print(f'Bucket su dung: {slots_used_17}|{m2}')