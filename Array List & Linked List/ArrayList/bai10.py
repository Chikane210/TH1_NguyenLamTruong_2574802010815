# Bài 10. Trộn hai danh sách đã sắp xếp
# Trộn hai array list đã sắp xếp thành một danh sách sắp xếp, dùng hai con trỏ.
# Ví dụ: [1,3,5] + [2,4] → [1,2,3,4,5]

def mergeSorted_list(arr1, arr2):
    n1 =len(arr1)
    n2 = len(arr2)
    res = []
    pointer1 = 0
    pointer2 = 0
    while pointer1 < n1 and pointer2 < n2:
        if arr1[pointer1] < arr2[pointer2]:
            res.append(arr1[pointer1])
            pointer1 += 1
        else:
            res.append(arr2[pointer2])
            pointer2 += 1
    while pointer1 < n1:
        res.append(arr1[pointer1])
        pointer1 +=1
    while pointer2 < n2:
        res.append(arr2[pointer2])
        pointer2 += 1
    return res

if __name__ == '__main__':
    list1 = [1, 3, 5]
    list2 = [2, 4]   
    merged_list = mergeSorted_list(list1, list2)
    print(f"{list1} + {list2} → {merged_list}")
        