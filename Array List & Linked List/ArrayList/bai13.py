# Bài 13. Trộn các khoảng (Merge Intervals)
# Cho danh sách các khoảng [start, end], gộp các khoảng giao nhau. Gợi ý: sắp xếp theo
# start rồi quét một lượt.
# Ví dụ: [[1,3],[2,6],[8,10]] → [[1,6],[8,10]]

def mergeIntervals(interval):
    interval.sort(key=lambda x: x[0])
    res = [interval[0]] 
    for i in range(1, len(interval)):
        last = res[-1]
        curr = interval[i]
        if curr[0] <= last[1]:
            last[1] = max(last[1], curr[1])
        else:
            res.append(curr)     
    return res

if __name__ == '__main__':
    interval = [[1,3],[2,6],[8,10]]
    print(mergeIntervals(interval))
