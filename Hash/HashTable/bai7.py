# Bài 7. Hệ số tải và rehashing
# Khi hệ số tải (load factor = n/m) vượt ngưỡng (vd 0.75), cấp phát bảng lớn hơn
# và băm lại toàn bộ phần tử. Cài đặt cơ chế này.
# Ví dụ: load > 0.75 -> tăng gấp đôi m, rehash

class HashTable:
    def __init__(self, size=8, nguong=0.75):
        self.size = size
        self.bang = [[] for i in range(size)]
        self.count = 0
        self.nguong = nguong
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def load_factor(self):
        return self.count / self.size
    def rehash(self):
        old_bang = self.bang
        self.size = self.size * 2
        self.bang = [[] for i in range(self.size)]
        self.count = 0
        for bucket in old_bang:
            for key, value in bucket:
                self.add(key, value)
    def add(self, key, value):
        index = self.hash_table(key)
        for cap in self.bang[index]:
            if cap[0] == key:
                cap[1] = value
                return
        self.bang[index].append([key, value])
        self.count += 1
        if self.load_factor() > self.nguong:
            self.rehash()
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
    def __str__(self):
        return str(self.bang)

if __name__ == '__main__':
    hash_table = HashTable(size=4, nguong=0.75)
    print(f'Kích thước ban đầu: {hash_table.size}')
    data = [('a', 1), ('b', 2), ('c', 3), ('d', 4), ('e', 5)]
    for key, value in data:
        hash_table.add(key, value)
        print(f'Add {key} -> size={hash_table.size}, count={hash_table.count}, load={hash_table.load_factor():}')
    print(hash_table)
    print(f'Tìm c -> {hash_table.find('c')}')