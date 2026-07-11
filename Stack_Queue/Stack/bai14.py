# Bài 14. Bài toán nhịp giá cổ phiếu (Stock Span)
# Với mỗi ngày, tính số ngày liên tiếp trước đó (kể cả hôm nay) mà giá ≤ giá hôm nay, dùng
# ngăn xếp.
# Ví dụ: giá = [100,80,60,70,60,75,85] → [1,1,1,2,1,4,6]

def push(stack, data):
    stack.append(data)
    
def pop(stack):
    return stack.pop()

def calculate_Stockspan(prices):
    n = len(prices)
    span = [0] * n
    stack = []
    for i in range(n):
        while stack and prices[i] >= prices[stack[-1]]:
            pop(stack)
        if not stack:
            span[i] = i + 1

        else:
            span[i] = i - stack[-1]
        push(stack, i)
    return span

if __name__ == '__main__':
    prices = [100, 80, 60, 70, 60, 75, 85]
    result = calculate_Stockspan(prices)
    
    print(f'Gia: {prices} -> {result}')
