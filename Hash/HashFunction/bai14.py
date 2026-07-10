# Bài 14. Bloom Filter
# Cài đặt Bloom filter dùng nhiều hàm băm để kiểm tra thành viên xấp xỉ (không âm tính
# giả). Phân tích xác suất dương tính giả theo số hàm băm k và kích thước bit m.
# Ví dụ: có thể báo 'có' nhầm, không bao giờ báo 'không' nhầm

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.m = size 
        self.k = num_hashes  
        self.bit_array = [0] * self.m  
        self.hash_seeds = [31, 37, 41, 43, 47, 53, 59, 61][:self.k]
    def _hash(self, item, seed):
        h_val = 0
        for char in str(item):
            h_val = (h_val * seed + ord(char)) % (10**9 + 7)
        return h_val % self.m
    def add(self, item):
        for seed in self.hash_seeds:
            idx = self._hash(item, seed)
            self.bit_array[idx] = 1  
    def contains(self, item):
        for seed in self.hash_seeds:
            index = self._hash(item, seed)
            if self.bit_array[index] == 0:
                return False
        return True

if __name__ == '__main__':
    bf = BloomFilter(size=20, num_hashes=3)
    trusted_emails = ['alice@gmail.com', 'bob@gmail.com']
    for email in trusted_emails:
        bf.add(email)
    print('alice@gmail.com có trong bộ lọc không?', bf.contains('alice@gmail.com'))
    print('hacker@gmail.com có trong bộ lọc không?', bf.contains('hacker@gmail.com'))
    fake_count = 0
    for i in range(100):
        test_str = f'random_user{i}'
        if bf.contains(test_str):
            print(f'Phát hiện dương tính giả! Chuỗi {test_str} chưa add nhưng bộ lọc vẫn báo')
            break