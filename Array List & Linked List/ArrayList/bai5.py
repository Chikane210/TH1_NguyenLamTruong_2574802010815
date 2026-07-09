# Bài 5. Duyệt và in phần tử
# Duyệt toàn bộ danh sách, in các phần tử; đếm số phần tử thỏa một điều kiện.
# Ví dụ: [1,2,3,4] → đếm số chẵn = 2

def count_evenNumbers(arr):
    even_numbers = [x for x in arr if x % 2 == 0]
    return len(even_numbers)     

if __name__ == '__main__':
    arr = [1,2,3,4,5,6,7,8]
    print(f'{arr}-> dem so chan = {count_evenNumbers(arr)}')