# Bài 9. BFS dùng hàng đợi
# Cài đặt duyệt theo chiều rộng (BFS) trên đồ thị/cây dùng hàng đợi; in thứ tự thăm các đỉnh.
# Ví dụ: BFS từ gốc → thứ tự theo tầng
from collections import deque

def BFS(start, adj):
    visited = set()
    queue = deque()
    
    visited.add(start)
    queue.append(start)
    res = []
    
    while queue:
        u = queue.popleft()
        res.append(u)
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
    return res

if __name__ == '__main__':
    graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}
    print(BFS(0,graph))