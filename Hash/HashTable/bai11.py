# Bài 11. Cài đặt HashSet
# Cài đặt tập hợp băm với add, contains, remove, đảm bảo không có phần tử trùng.
# Ví dụ: add 1,1,2 → set {1,2}

# Bài 11. Cài đặt HashSet
# Cài đặt tập hợp băm với add, contains, remove, đảm bảo không có phần tử trùng.
# Ví dụ: add 1,1,2 -> set {1,2}

class HashSet:
    def __init__(self, size=10):
        self.size = size
        self.bang = [[] for i in range(size)]
        self.count = 0
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def add(self, key):
        idx = self.hash_table(key)
        if key not in self.bang[idx]:
            self.bang[idx].append(key)
            self.count += 1
    def contains(self, key):
        idx = self.hash_table(key)
        return key in self.bang[idx]
    def remove(self, key):
        idx = self.hash_table(key)
        if key in self.bang[idx]:
            self.bang[idx].remove(key)
            self.count -= 1
            return True
        return False
    def to_set(self):
        res = set()
        for bucket in self.bang:
            for key in bucket:
                res.add(key)
        return res

if __name__ == '__main__':
    hash_set = HashSet()
    hash_set.add(1)
    hash_set.add(1)
    hash_set.add(2)

    print(f'add 1,1,2 -> {hash_set.to_set()}')
    print(f'contains(1) -> {hash_set.contains(1)}')
    print(f'contains(3) -> {hash_set.contains(3)}')

    hash_set.remove(1)
    print(f'remove(1) -> {hash_set.to_set()}')