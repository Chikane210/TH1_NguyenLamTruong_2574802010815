# Bài 13. Dãy liên tiếp dài nhất
# Tìm độ dài dãy số nguyên liên tiếp dài nhất trong một mảng (không cần kề nhau),
# trong O(n) dùng tập băm.
# Ví dụ: [100,4,200,1,3,2] -> 4 (dãy 1,2,3,4)

def day_lien_tiep_dai_nhat(arr):
    tap = set(arr)
    max_dai = 0
    for so in tap:
        if so - 1 not in tap:
            hien_tai = so
            dai = 1
            while hien_tai + 1 in tap:
                hien_tai += 1
                dai += 1
            max_dai = max(max_dai,dai)
    return max_dai 

if __name__ == '__main__':
    arr = [100, 4, 200, 1, 3, 2]
    print(f'{arr} -> {day_lien_tiep_dai_nhat(arr)}')