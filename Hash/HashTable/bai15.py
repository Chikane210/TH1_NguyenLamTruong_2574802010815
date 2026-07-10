# Bài 15. Băm nhất quán (Consistent Hashing)
# Thiết kế consistent hashing để phân tán khóa cho nhiều máy chủ sao cho khi thêm/bớt một
# máy chủ, số khóa phải di chuyển là tối thiểu (dùng vòng băm và nút ảo).
# Ví dụ: thêm 1 server → chỉ ~1/n khóa di chuyển

# Bài 15. Băm nhất quán (Consistent Hashing)
# Thiết kế consistent hashing để phân tán khóa cho nhiều máy chủ sao cho khi thêm/bớt
# một máy chủ, số khóa phải di chuyển là tối thiểu (dùng vòng băm và nút ảo).
# Ví dụ: thêm 1 server -> chỉ ~1/n khóa di chuyển

import hashlib
import bisect

class ConsistentHashing:
    def __init__(self, so_nut_ao=100):
        self.so_nut_ao = so_nut_ao  
        self.vong = {}              
        self.vi_tri_da_sap_xep = [] 
    def hash_so(self, key):
        return int(hashlib.md5(str(key).encode()).hexdigest(), 16)
    def them_server(self, ten_server):
        for i in range(self.so_nut_ao):
            vi_tri = self.hash_so(f'{ten_server}#{i}')
            self.vong[vi_tri] = ten_server
            bisect.insort(self.vi_tri_da_sap_xep, vi_tri)
    def bo_server(self, ten_server):
        for i in range(self.so_nut_ao):
            vi_tri = self.hash_so(f'{ten_server}#{i}')
            del self.vong[vi_tri]
            idx = bisect.bisect_left(self.vi_tri_da_sap_xep, vi_tri)
            self.vi_tri_da_sap_xep.pop(idx)
    def lay_server(self, key):
        if not self.vi_tri_da_sap_xep:
            return None
        vi_tri_key = self.hash_so(key)
        idx = bisect.bisect(self.vi_tri_da_sap_xep, vi_tri_key)
        if idx == len(self.vi_tri_da_sap_xep):
            idx = 0
        return self.vong[self.vi_tri_da_sap_xep[idx]]

if __name__ == '__main__':
    ch = ConsistentHashing(so_nut_ao=100)
    ch.them_server('server_A')
    ch.them_server('server_B')
    ch.them_server('server_C')
    khoa = [f'user_{i}' for i in range(20)]

    truoc = {k: ch.lay_server(k) for k in khoa}
    print('--- Phân bổ ban đầu (3 server) ---')
    for k in khoa:
        print(f'{k} -> {truoc[k]}')
    ch.them_server('server_D')
    sau = {k: ch.lay_server(k) for k in khoa}
    print('--- Phân bổ sau khi thêm server_D ---')
    so_di_chuyen = 0
    for k in khoa:
        if truoc[k] != sau[k]:
            so_di_chuyen += 1
            print(f'{k}: {truoc[k]} -> {sau[k]} (DI CHUYỂN)')
        else:
            print(f'{k}: {truoc[k]} (giữ nguyên)')
    print(f'Tổng số khóa di chuyển: {so_di_chuyen}/{len(khoa)} '
          f'({so_di_chuyen/len(khoa)*100:}%, kỳ vọng lý thuyết {100/4:}% vì có 4 server)')