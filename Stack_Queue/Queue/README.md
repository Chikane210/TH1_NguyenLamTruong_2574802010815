# Bài 13. Hàng đợi amortized O(1) từ hai ngăn xếp
# Chứng minh hàng đợi cài bằng hai ngăn xếp (Bài 6) có chi phí trung bình (amortized) O(1)
# mỗi thao tác. Phân tích bằng phương pháp kế toán (accounting).
# Ví dụ: mỗi phần tử chuyển stack tối đa 1 lần

Hàng đợi amortized sử dụng 2 ngăn xếp (inStack - enqueue, outStack - dequeue). 
Khi enqueue(data) ta sẽ push dữ liệu vào inStack -> O(1)
Đối với dequeue():
- Nếu out rỗng: đổ hết inStack sang outStack (pop từng phần tử của inStack, push vào outStack), rồi pop đỉnh của outStack - O(k) với k là độ dài của inStack
- Nếu outStack không rỗng: pop đỉnh của outStack trực tiếp -> O(1)

# Phương pháp kế toán (accounting method)
Định giá (charge) cho mỗi thao tác, gán: c_en = 3 credit, c_de = 1 credit
            Tổng credit đang gửi = 2 x len(inStack)
Kiểm tra các trường hợp:
- enqueue(data): charge = 3, chi phí thật = 1 -> dư 2 credit, push data vào 
=> Tổng credit tăng đúng bằng 2
- dequeue() với outStack không rỗng: charge = 1, chi phí thật = 1 
=> Tổng credit không đổi
- dequeue() với outStack rỗng:
    chi phí thật = 2k + 1
    mỗi phần tử k trong inStack có đúng 2 credit sẽ cung cấp đúng 2k credit để trả
    1 credit còn lại lấy từ charge của chính lệnh dequeue này, trả cho pop cuối cùng
=> Tổng trả = chi phí thật = 2k + 1 -> Lúc này inStack đã chi trả hết nên trở thành rỗng -> tổng credit đang gửi = 0

=> Vì ngân hàng không bao giờ âmvà mọi chi phí thực đều được trả đủ bởi charge + credit sẵn có nên chi phí amortized mỗi thao tác là O(1).




  
  