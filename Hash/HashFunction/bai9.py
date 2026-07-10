# Bài 9. Băm phổ quát (Universal Hashing)
# Cài đặt một họ hàm băm phổ quát, ví dụ h(k) = ((a·k + b) mod p) mod m với a, b ngẫu
# nhiên. Giải thích vì sao nó chống được đầu vào xấu cố ý.
# Ví dụ: chọn a,b ngẫu nhiên mỗi lần khởi tạo

import random
class UniversalHashTable:
    def __init__(self, num_buckets):
        self.m = num_buckets
        self.buckets = [[] for i in range(self.m)]  
        self.p = 1000003  
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)
    def hash(self, key):
        if isinstance(key, str):
            key = abs(hash(key))
        return ((self.a * key + self.b) % self.p) % self.m
    def insert(self, key, value):
        index = self.hash(key)
        for item in self.buckets[index]:
            if item[0] == key:
                item[1] = value
                return
        self.buckets[index].append([key, value])
    def search(self, key):
        index = self.hash(key)
        for item in self.buckets[index]:
            if item[0] == key:
                return item[1]
        return None 

if __name__ == '__main__':
    ht1 = UniversalHashTable(num_buckets=10)
    print(f'Hàm băm 1: a = {ht1.a}, b = {ht1.b}')
    print(f'Khóa 42 băm vào bucket: {ht1.hash(42)}')
    print(f'Khóa 99 băm vào bucket: {ht1.hash(99)}')
    
    ht2 = UniversalHashTable(num_buckets=10)
    print(f'Hàm băm 2: a = {ht2.a}, b = {ht2.b}')
    print(f'Khóa 42 băm vào bucket: {ht2.hash(42)}')
    print(f'Khóa 99 băm vào bucket: {ht2.hash(99)}')