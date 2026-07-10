# Bài 12. Tấn công hash flooding
# Minh họa tấn công hash flooding: tạo nhiều khóa cùng bucket khiến bảng băm suy biến về
# O(n) mỗi thao tác. Trình bày cách phòng chống (băm ngẫu nhiên hóa có khóa bí mật).
# Ví dụ: nhiều va chạm cố ý → bảng băm chậm O(n)

import time
import itertools

class VulnerableHashTable:
    def __init__(self, m=100):
        self.m = m
        self.table = [[] for i in range(m)]
    def hash(self, key):
        return sum(ord(char) for char in str(key)) % self.m
    def insert(self, key, value):
        idx = self.hash(key)
        self.table[idx].append((key, value))
    def search(self, key):
        index = self.hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

if __name__ == '__main__':
    hacker_inputs = [''.join(p) for p in itertools.permutations('abcdefgh')]
    bad_data = hacker_inputs[:5000]
    ht = VulnerableHashTable(m=100)
    for i, key in enumerate(bad_data):
        ht.insert(key, f'value_{i}')
    start_time = time.time()
    for key in bad_data:
        ht.search(key)
    end_time = time.time()
    print(f'Thời gian tìm kiếm trên bảng băm BỊ TẤN CÔNG: {end_time - start_time:.4f} giây')
    lengths = [len(bucket) for bucket in ht.table]
    print(f'Số phần tử ở bucket cao nhất: {max(lengths)} / 5000 phần tử!')