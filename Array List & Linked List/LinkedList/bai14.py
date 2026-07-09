# Bài 14. Cộng hai số biểu diễn bằng linked list
# Hai số nguyên được lưu ngược trong hai danh sách (mỗi nút một chữ số). Tính tổng và trả về
# danh sách kết quả, xử lý nhớ (carry).
# Ví dụ: (2→4→3) + (5→6→4) → 7→0→8 (342+465=807)

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next
        
class LinkedList:
    def __init__(self):
        self.head = None       
    def push_back(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def add_twoNumbers(l1, l2):
        node_copy = Node(0)
        tail = node_copy
        carry = 0
        while l1 or l2 or carry:
            if l1:
                val1 = l1.val
            else:
                val1 = 0
            if l2:
                val2 = l2.val 
            else:
                val2 = 0
            current_sum = val1 + val2 + carry
            carry = current_sum // 10
            digit = current_sum % 10
            tail.next = Node(digit)
            tail = tail.next
            if l1:
                l1 = l1.next
            if l2: 
                l2 = l2.next
        return node_copy.next

    def print_list(self):
        val = []
        current = self.head
        while current:
            val.append(str(current.val))
            current = current.next
        print("->".join(val) + "->null")

if __name__ == '__main__':
    num1 = LinkedList()
    arr = [3,4,2]
    for i in arr:
        num1.push_back(i)
    num1.print_list()

    num2 = LinkedList()
    arr2 = [4,6,5]
    for i in arr2:
        num2.push_back(i)
    num2.print_list()
    result_head = LinkedList.add_twoNumbers(num1.head, num2.head)
    result_list = LinkedList()
    result_list.head = result_head
    result_list.print_list()