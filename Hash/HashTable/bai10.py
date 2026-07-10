# Bài 10. Phần tử không lặp đầu tiên
# Tìm phần tử đầu tiên không bị lặp trong một dãy (ví dụ ký tự đầu tiên xuất hiện một lần)
# dùng bảng băm đếm.
# Ví dụ: 'leetcode' → 'l'

# Bài 10. Phần tử không lặp đầu tiên
# Tìm phần tử đầu tiên không bị lặp trong một dãy (ví dụ ký tự đầu tiên xuất hiện một lần)
# dùng bảng băm đếm.
# Ví dụ: 'leetcode' -> 'l'

def no_duplicateElement(day):
    count = {}
    for pt in day:
        count[pt] = count.get(pt, 0) + 1
    for pt in day:
        if count[pt] == 1:
            return pt
    return None

if __name__ == '__main__':
    string = 'leetcode'
    print(f'{string} -> {no_duplicateElement(string)}')