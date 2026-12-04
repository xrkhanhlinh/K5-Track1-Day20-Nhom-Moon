# Ghi nhận rà soát từ người dùng

## Nhãn

Người dùng cho biết đã cùng bạn chốt các nhãn AI đã làm. Ghi nhận đây là phản hồi xác nhận của người dùng, không tiếp tục mặc định chưa có người xem nhãn.

Người dùng đã xác nhận phạm vi gồm **cả phiếu 30 tin lẫn mẫu 300 tin**. Đã điền 30 nhãn chốt theo dự đoán được nhóm chấp nhận, lưu mã SHA-256 bản CSV được duyệt trong `review-confirmations.json`. Hai cột nhãn cá nhân độc lập vẫn để trống vì không có kết quả hai lượt gắn riêng được cung cấp. So dự đoán v2 với nhãn chốt khớp 30/30, baseline khớp 21/30; đây là mức nhất quán sau khi duyệt AI, không thay thế một lần đánh giá độc lập chưa xem AI.

## Quan sát kiểm tay

Người dùng mô tả những người được xem xét thường chỉ xem video, không ghi chú hoặc hỏi. Sau đó xác nhận đã đối chiếu thủ công 10 cặp với luật đạt 80%: **khớp 9/10**, cặp lệch có mã nhóm tự đặt **P07–V03**, lý do nhóm ghi nhận là đoạn xem lặp khiến đánh giá thời lượng và kết quả hệ thống chưa đồng nhất. Đang chờ quy đổi sang `ma_hv` / `video` trong nguồn để mở đúng các event và kết luận nguyên nhân. Chưa có căn cứ cho biết đây có phải cùng mẫu seed 20 đã tạo tự động không, nên không gán xác nhận vào các ID của mẫu đó.

Đối chiếu toàn tập 17–30/11, sau lọc: 201/308 người có log video không có tin chat hoặc bản viết sổ trong cùng kỳ (65,26%). Trong nhóm này, 39/201 người có ít nhất một video phát đủ 80% độ dài duy nhất (19,40%). Các số này tính từ toàn tập, không phải kết quả của mẫu kiểm tay 10 cặp.

Không hỏi hay viết sổ không tự chứng minh không hiểu bài; không có bản viết sổ cũng không loại trừ ghi chú ở ngoài app. Kiểm tay theo đề cần so kết luận xem đủ của từng cặp người × video với luật hợp đoạn; không cần người đó phải có chat hoặc ghi chú mới kiểm được.
