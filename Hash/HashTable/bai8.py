# Bài 8. Quadratic probing / double hashing
# Cài đặt quadratic probing và double hashing để giảm hiện tượng gom cụm (clustering) so
# với linear probing.
# Ví dụ: bước dò = h2(k) thay vì 1

# Bài 8. Quadratic probing / double hashing
# Cài đặt quadratic probing và double hashing để giảm hiện tượng gom cụm (clustering)
# so với linear probing.
# Ví dụ: bước dò = h2(k) thay vì 1

class QuadraticHashTable:
    def __init__(self, size=11):
        self.size = size
        self.bang = [None] * size
        self.count = 0
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def add(self, key, value):
        if self.count == self.size:
            return
        h = self.hash_table(key)
        i = 0
        while i < self.size:
            index = (h + i * i) % self.size
            if self.bang[index] is None or self.bang[index][0] == key:
                self.bang[index] = (key, value)
                self.count += 1
                return
            i += 1
    def find(self, key):
        h = self.hash_table(key)
        i = 0
        while i < self.size:
            index = (h + i * i) % self.size
            if self.bang[index] is None:
                return None
            if self.bang[index][0] == key:
                return self.bang[index][1]
            i += 1
        return None
    def delete(self, key):
        h = self.hash_table(key)
        i = 0
        while i < self.size:
            index = (h + i * i) % self.size
            if self.bang[index] is None:
                return False
            if self.bang[index][0] == key:
                self.bang[index] = None
                self.count -= 1
                return True
            i += 1
        return False

class DoubleHashTable:
    def __init__(self, size=11):
        self.size = size
        self.bang = [None] * size
        self.count = 0
    def h1(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def h2(self, key):
        return 1 + (sum(ord(c) for c in str(key)) % (self.size - 1))
    def add(self, key, value):
        if self.count == self.size:
            return
        h = self.h1(key)
        buoc = self.h2(key)
        i = 0
        while i < self.size:
            index = (h + i * buoc) % self.size
            if self.bang[index] is None or self.bang[index][0] == key:
                self.bang[index] = (key, value)
                self.count += 1
                return
            i += 1
    def find(self, key):
        h = self.h1(key)
        buoc = self.h2(key)
        i = 0
        while i < self.size:
            index = (h + i * buoc) % self.size
            if self.bang[index] is None:
                return None
            if self.bang[index][0] == key:
                return self.bang[index][1]
            i += 1
        return None
    def delete(self, key):
        h = self.h1(key)
        buoc = self.h2(key)
        i = 0
        while i < self.size:
            index = (h + i * buoc) % self.size
            if self.bang[index] is None:
                return False
            if self.bang[index][0] == key:
                self.bang[index] = None
                self.count -= 1
                return True
            i += 1
        return False

if __name__ == '__main__':
    print('--- Quadratic Probing ---')
    quadratic_hash_table = QuadraticHashTable(size=11)
    for key in ['a', 'b', 'l', 'c']:  #
        quadratic_hash_table.add(key, key.upper())
    print(f'Bảng: {quadratic_hash_table.bang}')
    print(f'Tìm l -> {quadratic_hash_table.find('l')}')

    print('--- Double Hashing ---')
    double_hash_table = DoubleHashTable(size=11)
    for key in ['a', 'b', 'l', 'c']:
        double_hash_table.add(key, key.upper())
    print(f'Bảng: {double_hash_table.bang}')
    print(f'Tìm l -> {double_hash_table.find('l')}')