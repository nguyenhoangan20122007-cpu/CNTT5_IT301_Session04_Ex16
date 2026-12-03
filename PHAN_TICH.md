Phân tích và thiết kế đếm cách chọn ô quà MoMo

Đầu vào và đầu ra

choose_count_v1 và choose_count_v2 nhận n kiểu int là số ô và k kiểu int là số ô cần chọn. Hai hàm trả về số cách kiểu int, không kể thứ tự chọn. Ví dụ, 5 ô chọn 2 cho kết quả 10. Chọn 0 ô hoặc chọn hết n ô cho đúng 1 cách, kể cả n = k = 0. Nếu k < 0 hoặc k > n, hai hàm trả về 0.

prize_message nhận n và k kiểu int, trả về thông báo kiểu str. Nếu n hoặc k không phải số nguyên dương, hàm trả về Dữ liệu trò chơi không hợp lệ. Vì vậy, chọn 0 là một trường hợp đếm hợp lệ trong hai hàm đếm, còn trò chơi yêu cầu chọn ít nhất một ô. Nếu n và k đều dương nhưng k > n, hàm trả về Không đủ ô: cần chọn k ô nhưng chỉ có n ô. Nếu dữ liệu hợp lệ, thông báo nêu số cách chọn, k và n, chẳng hạn Có 10 cách chọn 2 ô trong 5 ô.

Kết quả có thể vượt phạm vi của số nguyên 64 bit. Với 300 ô chọn 150, kết quả có 89 chữ số. Hai cách đếm dùng phép toán số nguyên từ đầu đến cuối. Thông báo cho 40 ô chọn 20 và 300 ô chọn 150 dùng giải pháp lặp để tránh vượt giới hạn đệ quy.

Giải pháp 1 – Đệ quy Pascal có lưu kết quả

Xét ô cuối cùng. Nếu chọn nó thì còn chọn k − 1 ô trong n − 1 ô, nếu bỏ qua nó thì còn chọn k ô trong n − 1 ô. Cộng hai số cách và lưu theo cặp (n, k) để dùng lại khi gặp cùng bài toán con. Với 5 ô chọn 2, nhóm chọn ô cuối có 4 cách và nhóm bỏ ô cuối có 6 cách.

Trường hợp cơ sở là k = 0 hoặc k = n, đều trả về 1. Điều kiện biên k < 0 hoặc k > n trả về 0 trước khi gọi đệ quy.

Phần ghép cộng kết quả của C(n − 1, k − 1) và C(n − 1, k). Hai trường hợp này rời nhau và bao phủ toàn bộ cách chọn.

Mỗi lời gọi con giảm n đi một. Lời gọi dừng ở một trong hai biên hoặc khi tìm thấy kết quả trong bộ nhớ đệm. Với 0 < k < n, độ sâu tối đa là n khung gọi của hàm đệ quy, cộng một khung của hàm bên ngoài. Khi môi trường chạy đạt giới hạn đệ quy, hàm bên ngoài dùng giải pháp 2 để trả kết quả.

Mã giả giải pháp 1

Nếu k ngoài đoạn từ 0 đến n, trả về 0. Tạo bộ nhớ đệm rỗng rồi bắt đầu tính C(n, k).

Khi tính C(a, b), trả ngay kết quả đã lưu nếu cặp (a, b) có trong bộ nhớ đệm.

Nếu b = 0 hoặc b = a, lưu kết quả 1. Ngược lại, tính C(a − 1, b − 1) và C(a − 1, b), cộng hai kết quả rồi lưu.

Trả kết quả đã lưu. Nếu hết độ sâu đệ quy, dùng giải pháp 2.

Chạy tay giải pháp 1 với 5 ô chọn 2

C(5,2) = 4 + 6 = 10

├─ C(4,1) = 1 + 3 = 4

│  ├─ C(3,0) = 1

│  └─ C(3,1) = 1 + 2 = 3

│     ├─ C(2,0) = 1

│     └─ C(2,1) = 1 + 1 = 2

│        ├─ C(1,0) = 1

│        └─ C(1,1) = 1

└─ C(4,2) = 3 + 3 = 6

　 ├─ C(3,1) = 3, gặp lại nên lấy kết quả đã lưu

　 └─ C(3,2) = 2 + 1 = 3

　 　 ├─ C(2,1) = 2, gặp lại nên lấy kết quả đã lưu

　 　 └─ C(2,2) = 1

Tổng cộng có 13 lời gọi hàm đệ quy, tính cả lời gọi gốc. Trong đó 11 cặp được tính lần đầu và 2 lời gọi dùng lại kết quả. Hai bài toán con lặp lại là C(3,1) và C(2,1).

Giải pháp 2 – Tính theo tích và chia nguyên

Chọn k ô tương ứng với bỏ n − k ô, nên dùng m = min(k, n − k) để giảm số bước. Bắt đầu từ 1 rồi cập nhật kết quả lần lượt bằng phép nhân với n − m + i và phép chia nguyên cho i, với i chạy từ 1 đến m. Sau bước i, kết quả là C(n − m + i, i), nên phép chia luôn chia hết và bước cuối cho C(n, m) = C(n, k).

Mã giả giải pháp 2

Nếu k ngoài đoạn từ 0 đến n, trả về 0.

Đặt m = min(k, n − k) và số_cách = 1.

Với i từ 1 đến m, gán số_cách = số_cách × (n − m + i) // i.

Trả về số_cách.

Chạy tay giải pháp 2 với 5 ô chọn 2

Với n = 5 và k = 2, m = 2. Giá trị đầu là C(3,0) = 1.

Bước i | Giá trị trước | Thừa số | Số chia | Giá trị sau

1 | 1 | 4 | 1 | 4 = C(4,1)

2 | 4 | 5 | 2 | 10 = C(5,2)

Có hai lần cập nhật kết quả sau khi khởi tạo. Mỗi giá trị được tính một lần và dùng cho bước tiếp theo. Phương pháp dùng một vòng lặp và không có bài toán con lặp lại.

Đo hiệu năng

Máy đo dùng Intel Core i5-13420H thế hệ 13, Windows 64 bit và CPython 3.12.14. Với mỗi cặp n, k, dùng timeit đo 7 đợt, mỗi đợt gọi mỗi giải pháp 1.000 lần. Lấy trung vị theo từng giải pháp rồi chia cho số lần gọi để ra thời gian trung bình của một lời gọi trong đợt trung vị. Giải pháp 1 bắt đầu với bộ nhớ đệm rỗng ở mỗi lần gọi.

Dùng một biến đếm để ghi số lần vào hàm đệ quy trong một lần chạy riêng. Tổng lời gọi tính cả lần đầu và các lần trả thẳng từ bộ nhớ đệm. Số bài toán tính lần đầu bằng số cặp được lưu. Phép đo thời gian không bật bộ đếm.

n | k | Giải pháp 1 (µs) | Giải pháp 2 (µs) | Tổng lời gọi đệ quy | Tính lần đầu | Dùng lại kết quả

16 | 8 | 14,911 | 0,490 | 129 | 80 | 49

18 | 9 | 19,213 | 0,532 | 163 | 99 | 64

20 | 10 | 23,702 | 0,590 | 201 | 120 | 81

22 | 11 | 28,742 | 0,615 | 243 | 143 | 100

So sánh theo năm tiêu chí

Tiêu chí | Giải pháp 1 | Giải pháp 2

Thời gian Big-O | O(nk) phép toán với đầu vào 0 < k < n vì mỗi cặp được tính một lần | O(m) phép toán, trong đó m = min(k, n − k).

Bộ nhớ phụ Big-O | O(nk) ô lưu kết quả và O(n) khung gọi đệ quy | O(1) biến số nguyên và O(1) khung gọi.

Kết quả đo | Từ 14,911 đến 28,742 µs ở các kích thước thử | Từ 0,490 đến 0,615 µs ở các kích thước thử.

Dễ đọc và dễ bảo trì | Bám sát hai trường hợp chọn hoặc bỏ ô cuối, cần theo dõi bộ nhớ đệm và giới hạn đệ quy | Vòng lặp ngắn, cần hiểu tính đối xứng và lý do phép chia ở mỗi bước luôn chia hết.

Phù hợp bối cảnh | Phù hợp minh họa cách tái sử dụng bài toán con | Phù hợp sinh thông báo nhanh cho bản đồ lớn.

Các độ phức tạp trên đếm số phép toán số nguyên và số ô lưu. Số nguyên Python có thể dài nhiều chữ số, nên mỗi phép nhân, chia hoặc cộng có chi phí phụ thuộc vào độ dài toán hạng. Trong giải pháp 2, số biến giữ nguyên nhưng số bit để lưu các giá trị tăng theo độ lớn kết quả.

Lựa chọn cho prize_message

Dùng giải pháp 2 vì số bước ít hơn, chỉ giữ vài biến và dùng vòng lặp nên không phụ thuộc độ sâu đệ quy. Trên máy đo, toàn bộ lời gọi tạo thông báo với 40 ô chọn 20 mất khoảng 1,486 µs. Với 300 ô chọn 150, lời gọi mất khoảng 12,580 µs và trả kết quả 89 chữ số dưới giới hạn 2 giây. Hai hàm đếm được đối chiếu với hàng thứ 300 của tam giác Pascal và cho cùng kết quả.
