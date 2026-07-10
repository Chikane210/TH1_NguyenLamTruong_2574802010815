# Bài 6. So sánh chaining vs open addressing
# Cài cả hai cách xử lý va chạm và so sánh: bộ nhớ, hiệu năng khi hệ số tải cao,
# và cách xử lý xóa phần tử.
# Ví dụ: phân tích ưu/nhược của hai phương pháp

import time
import random
import string

# ----- Cách 1: Chaining (mỗi ô chứa 1 danh sách) -----
class ChaininHashTable:
    def __init__(self, size=10):
        self.size = size
        self.bang = [[] for i in range(size)]
        self.count = 0
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size

    def add(self, key, value):
        index = self.hash_table(key)
        for cap in self.bang[index]:
            if cap[0] == key:
                cap[1] = value
                return
        self.bang[index].append([key, value])
        self.count += 1
    def find(self, key):
        index = self.hash_table(key)
        for cap in self.bang[index]:
            if cap[0] == key:
                return cap[1]
        return None
    def delete(self, key):
        index = self.hash_table(key)
        for i, cap in enumerate(self.bang[index]):
            if cap[0] == key:
                del self.bang[index][i]
                self.count -= 1
                return True
        return False
    def loadFactor(self):
        return self.count / self.size


# ----- Cách 2: Open Addressing (Linear Probing) -----
class OpenAddrHashTable:
    def __init__(self, size=10):
        self.size = size
        self.bang = [None] * size
        self.count = 0
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def add(self, key, value):
        if self.count == self.size:
            return
        index = self.hash_table(key)
        while self.bang[index] is not None:
            if self.bang[index][0] == key:
                self.bang[index] = (key, value)
                return
            index = (index + 1) % self.size
        self.bang[index] = (key, value)
        self.count += 1
    def find(self, key):
        index = self.hash_table(key)
        dem = 0
        while self.bang[index] is not None and dem < self.size:
            if self.bang[index] != 'Da xoa' and self.bang[index][0] == key:
                return self.bang[index][1]
            index = (index + 1) % self.size
            dem += 1
        return None
    def delete(self, key):
        index = self.hash_table(key)
        dem = 0
        while self.bang[index] is not None and dem < self.size:
            if self.bang[index] != 'Da xoa' and self.bang[index][0] == key:
                self.bang[index] = 'Da xoa'
                self.count -= 1
                return True
            index = (index + 1) % self.size
            dem += 1
        return False
    def loadFactor(self):
        return self.count / self.size

def efficiency(class_bang, so_luong, size):
    bb = class_bang(size)
    keys = [''.join(random.choices(string.ascii_lowercase, k=5)) for _ in range(so_luong)]
    t0 = time.time()
    for k in keys:
        bb.add(k, 1)
    t_add = time.time() - t0
    t0 = time.time()
    for k in keys:
        bb.find(k)
    t_find = time.time() - t0
    return t_add, t_find, bb.loadFactor()

if __name__ == '__main__':
    print('--- Chaining ---')
    bc = ChaininHashTable(5)
    bc.add('a', 1)
    bc.add('f', 2)  
    print(f'Bảng: {bc.bang}')
    bc.delete('a')
    print(f'Sau khi xóa a: {bc.bang}')

    print('--- Open Addressing ---')
    bo = OpenAddrHashTable(5)
    bo.add('a', 1)
    bo.add('f', 2)
    print(f'Bảng: {bo.bang}')
    bo.delete('a')
    print(f'Sau khi xóa a: {bo.bang}')
    so_luong = 800
    size = 1000  
    t_add_c, t_find_c, download_c = efficiency(ChaininHashTable, so_luong, size)
    t_add_o, t_find_o, download_o = efficiency(OpenAddrHashTable, so_luong, size)
    print(f'Chaining : add = {t_add_c}s, find = {t_find_c}s, load factor = {download_c}')
    print(f'Open Addr : add = {t_add_o}s, find = {t_find_o}s, load factor = {download_o}')