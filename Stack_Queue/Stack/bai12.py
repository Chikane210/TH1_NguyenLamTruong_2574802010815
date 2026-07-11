# Bài 12. Hình chữ nhật lớn nhất trong histogram
# Cho dãy chiều cao các cột, tìm diện tích hình chữ nhật lớn nhất chứa trong histogram,
# dùng ngăn xếp trong O(n).
# Ví dụ: h = [2,1,5,6,2,3] → 10
def push(stack, data):
    stack.append(data)
    
def pop(stack):
    return stack.pop()

def largestRectangle_in_Histogram(height_arr):
    heights = height_arr + [0]
    stack = []
    max_area = 0
    for i in range(len(heights)):
        while stack and heights[i] < heights[stack[-1]]:
            topStack = pop(stack)
            height = heights[topStack]
            if not stack:
                width = i
            else:
                width = i - stack[-1] - 1
            area = height * width
            if area > max_area:
                max_area = area
        push(stack, i)
    return max_area

if __name__ == '__main__':
    h = [2,1,5,6,2,3]
    print(f'{h} -> {largestRectangle_in_Histogram(h)}')