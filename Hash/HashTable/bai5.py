# Bài 5. Nhóm theo khóa (group by)
# Nhóm các phần tử theo một khóa dẫn xuất, dùng bảng băm ánh xạ khóa -> danh sách.
# Ví dụ: nhóm từ theo chữ cái đầu

def groupBykey(arr, key_f):
    res = {}
    for i in arr:
        key = key_f(i)
        if key in res:
            res[key].append(i)
        else:
            res[key] = [i]
    return res

if __name__ == '__main__':
    word = ['apple','banana','avocado','blueberry','cherry']
    print(f'{word} -> {groupBykey(word, lambda w: w[0])}')