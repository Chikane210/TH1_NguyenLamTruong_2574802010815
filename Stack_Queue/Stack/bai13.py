# Bài 13. DFS dùng ngăn xếp (khử đệ quy)
# Cài đặt duyệt theo chiều sâu (DFS) trên đồ thị/cây không dùng đệ quy mà dùng ngăn xếp
# tường minh.
# Ví dụ: thay call stack bằng stack thủ công

# Bài 13. DFS dùng ngăn xếp (khử đệ quy)
# Cài đặt duyệt theo chiều sâu (DFS) trên đồ thị/cây không dùng đệ quy mà dùng ngăn xếp
# tường minh.
# Ví dụ: thay call stack bằng stack thủ công

from collections import deque

def DFS(start, adj):
    visited = set()
    stack = deque()
    res = []
    stack.append(start)
    while stack:
        u = stack.pop()
        if u not in visited:
            visited.add(u)
            res.append(u)
            for v in reversed(adj[u]):
                if v not in visited:
                    stack.append(v)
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
    print(DFS(0, graph))