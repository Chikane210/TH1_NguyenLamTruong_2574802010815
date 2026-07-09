# Bài 14. Mảng động 2 chiều
# Cài đặt một danh sách 2 chiều (ma trận động) cho phép thêm hàng/cột linh hoạt và truy cập
# phần tử (i, j) trong O(1).
# Ví dụ: thêm hàng, set(i,j,val), get(i,j)

def create_matrix(rows, cols, default_val=0):
    return [[default_val for i in range(cols)] for i in range(rows)]

def get_element(matrix, i, j):
    if matrix and matrix[0] and 0 <= i < len(matrix) and 0 <= j < len(matrix[0]):
        return matrix[i][j]
    return None

def set_element(matrix, i, j, val):
    matrix[i][j] = val
        
def add_row(matrix, new_row=None, default_val=0):
    if matrix and matrix[0]: 
        cols = len(matrix[0])
    else:
        cols = 0
    if new_row is None:
        new_row = [default_val] * cols 
    matrix.append(list(new_row))

def add_col(matrix, default_val=0):
    if not matrix:
        matrix.append([default_val])
    elif len(matrix) > 0 and len(matrix[0]) == 0:
        for row in matrix:
            row.append(default_val)
    else:
        for row in matrix:
            row.append(default_val)

def display_matrix(matrix):
    if not matrix or not matrix[0]:
        print('Matrix rong')
    else:
        for row in matrix:
            print(row)

if __name__ == '__main__':
    matrix = create_matrix(3,3,0)
    display_matrix(matrix)
    print()
    
    set_element(matrix, 2,1,99)
    display_matrix(matrix)
    print(get_element(matrix,2,1))
    
    arr = []
    add_col(arr, 5)        
    display_matrix(arr)
    

    