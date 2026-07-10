# Bài 14. Xóa lười trong open addressing
# Cài đặt xóa lười (lazy deletion) bằng nhãn "đã xóa" (tombstone) để không phá vỡ chuỗi dò
# tìm. Thảo luận khi nào cần dọn dẹp lại bảng.
# Ví dụ: đánh dấu DELETED thay vì xóa hẳn# Bài 14. Xóa lười trong open addressing
# Cài đặt xóa lười (lazy deletion) bằng nhãn "đã xóa" (tombstone) để không phá vỡ
# chuỗi dò tìm. Thảo luận khi nào cần dọn dẹp lại bảng.
# Ví dụ: đánh dấu DELETED thay vì xóa hẳn

DELETED = object()  
class LazyDeleteHashTable:
    def __init__(self, size=10):
        self.size = size
        self.bang = [None] * size
        self.count = 0       
        self.so_tombstone = 0 
    def hash_table(self, key):
        return sum(ord(c) for c in str(key)) % self.size
    def add(self, key, value):
        if self.count + self.so_tombstone == self.size:
            return  
        index = self.hash_table(key)
        vi_tri_trong_dau_tien = None  
        while self.bang[index] is not None:
            if self.bang[index] is DELETED:
                if vi_tri_trong_dau_tien is None:
                    vi_tri_trong_dau_tien = index
            elif self.bang[index][0] == key:
                self.bang[index] = (key, value)  
                return
            index = (index + 1) % self.size
        if vi_tri_trong_dau_tien is not None:
            self.bang[vi_tri_trong_dau_tien] = (key, value)
            self.so_tombstone -= 1
        else:
            self.bang[index] = (key, value)
        self.count += 1
    def find(self, key):
        index = self.hash_table(key)
        dem = 0
        while self.bang[index] is not None and dem < self.size:
            if self.bang[index] is not DELETED and self.bang[index][0] == key:
                return self.bang[index][1]
            index = (index + 1) % self.size
            dem += 1
        return None

    def delete(self, key):
        index = self.hash_table(key)
        dem = 0
        while self.bang[index] is not None and dem < self.size:
            if self.bang[index] is not DELETED and self.bang[index][0] == key:
                self.bang[index] = DELETED 
                self.count -= 1
                self.so_tombstone += 1
                return True
            index = (index + 1) % self.size
            dem += 1
        return False

    def clean(self):
        cu = self.bang
        self.bang = [None] * self.size
        self.count = 0
        self.so_tombstone = 0
        for o in cu:
            if o is not None and o is not DELETED:
                self.add(o[0], o[1])
    def __str__(self):
        return str(['DELETED' if o is DELETED else o for o in self.bang])

if __name__ == '__main__':
    bb = LazyDeleteHashTable(size=7)
    bb.add('a', 1)
    bb.add('h', 2)  
    bb.add('o', 3)

    print(f'Bảng ban đầu: {bb}')

    bb.delete('h')
    print(f"Sau khi xóa 'h': {bb}")
    print(f"Tìm 'o' vẫn thấy xuyên qua tombstone -> {bb.find('o')}")

    bb.add('x', 99)
    print(f"Sau khi thêm 'x' (tái dùng ô tombstone): {bb}")

    bb.delete('a')
    bb.delete('o')
    print(f'Số tombstone hiện tại: {bb.so_tombstone}')
    bb.clean()
    print(f'Sau khi dọn dẹp: {bb}')