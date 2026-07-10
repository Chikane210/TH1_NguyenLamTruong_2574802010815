# Bài 15. MinHash ước lượng độ tương đồng
# Dùng MinHash (nhiều hàm băm) để ước lượng độ tương đồng Jaccard giữa hai tập hợp lớn
# mà không cần so sánh trực tiếp toàn bộ.
# Ví dụ: xấp xỉ |A∩B| / |A∪B| bằng các min-hash

import random

class MinHashEstimator:
    def __init__(self, num_hashes, num_buckets=1000003):
        self.k = num_hashes    
        self.m = num_buckets   
        self.p = 1000003         
        self.hash_params = []
        for _ in range(self.k):
            a = random.randint(1, self.p - 1)
            b = random.randint(0, self.p - 1)
            self.hash_params.append((a, b))
            
    def _hash(self, item, hash_idx):
        a, b = self.hash_params[hash_idx]
        if isinstance(item, str):
            item = abs(hash(item))
        return ((a * item + b) % self.p) % self.m

    def compute_signature(self, s):
        signature = [float('inf')] * self.k
        for item in s:
            for i in range(self.k):
                h_val = self._hash(item, i)
                if h_val < signature[i]:
                    signature[i] = h_val
        return signature

    def estimate_jaccard(self, sigA, sigB):
        matches = 0
        for i in range(self.k):
            if sigA[i] == sigB[i]:
                matches += 1
        return matches / self.k
def exact_jaccard(setA, setB):
    intersection = len(setA.intersection(setB))
    union = len(setA.union(setB))
    return intersection / union if union > 0 else 0

if __name__ == '__main__':
    set_A = set(range(1, 10000))                 
    set_B = set(range(3000, 12000))               
    k_hashes = 200
    minhash = MinHashEstimator(num_hashes=k_hashes)
    
    sig_A = minhash.compute_signature(set_A)
    sig_B = minhash.compute_signature(set_B)
    
    jaccard_real = exact_jaccard(set_A, set_B)
    jaccard_estimated = minhash.estimate_jaccard(sig_A, sig_B)
    print(f'Kích thước tập A: {len(set_A)} | Kích thước tập B: {len(set_B)}')
    print(f'Kích thước chữ ký sau khi nén: {k_hashes}')
    print(f'Độ tương đồng Jaccard CHÍNH XÁC : {jaccard_real}')
    print(f'Độ tương đồng Jaccard ƯỚC LƯỢNG : {jaccard_estimated}')
    print(f'Sai số lệch (Error)             : {abs(jaccard_real - jaccard_estimated)}')