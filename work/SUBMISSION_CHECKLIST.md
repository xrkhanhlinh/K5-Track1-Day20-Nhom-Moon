# Bảng kiểm bài nộp

| Yêu cầu | Trạng thái | Bằng chứng / việc còn cần |
|---|---|---|
| Bản đồ dấu vết ≥5 dòng, core action cho 4 phạm vi | Đã có | 1-product.md |
| Quan sát nhịp từ data | Đã có | Active theo ngày và khoảng ngày liên tiếp |
| Ảnh trải nghiệm Snoop | Chờ bằng chứng thực tế | Thêm work/img/snoop-1.png và nhận xét cá nhân |
| Bộ 6–8 metric; retention 6 thành phần | Đã có | 2-metrics-dashboard.md; 8 metric và proxy outcome được ghi rõ |
| Lọc tài khoản / UAT | Đã làm theo bằng chứng có | Dev / coach bị loại; lớp chưa rõ tách riêng; chưa có cờ UAT để xác nhận hết |
| Năm ngã rẽ có số hai phương án | Đã có | Bảng N1–N5, độ nhạy ngưỡng / mẫu số |
| Kiểm tay 10 cặp | Nhóm xác nhận đã làm; khớp 9/10 | review-confirmations.json; cặp P07–V03 liên quan đoạn lặp, chờ nối mã gốc để truy nguyên |
| Đối chiếu hai câu hỏi với AI | Đã có | Câu trả lời cùng phiên được ghi rõ; kiểm thuật toán độc lập ở verify.py |
| Dashboard đủ A/B/C, tối đa 6 thẻ | Đã có | dashboard.png và dashboard.html chỉ chứa tổng hợp |
| 3 insight và 3 giả thuyết | Đã có | Chặng 2; H3 đối chiếu ở agreement.md |
| Bộ nhãn B 5–8 nhãn | Đã có | 8 nhãn, 2 ví dụ và trường hợp dễ nhầm mỗi nhãn |
| Model gắn 300 tin | Đã có | labels.csv; seed và danh sách mẫu lưu riêng |
| Duyệt và chốt 30 / 300 nhãn | Nhóm xác nhận đã chốt | 30 nhãn chốt đã ghi trong hand-labels.csv; 300 nhãn có SHA-256 bản duyệt |
| Hai lượt nhãn tay độc lập | Chưa có bảng kết quả gắn riêng | Chốt chung sau xem AI không thay được agreement trước khi chốt |
| Đối chiếu dự đoán với nhãn chốt | Đã có | Baseline 21/30; model v2 30/30, ma trận và giới hạn quy trình duyệt ở agreement.md |
| Model trước / sau prompt trên gold độc lập | Chưa đủ bằng chứng | Baseline không phải lượt chạy model v1; chưa có holdout sạch |
| 4 pro user đọc đầy đủ và gắn A mọi tin | Đã có | 55 nhãn pro-labels.csv, 4-segments.md |
| Chấm 5 câu AI / người; hai insight đủ ID từ hai người | Đã có AI hỗ trợ | 20 lượt rubric, chưa phải thẩm định chuyên gia |
| Trả lời sếp, đề xuất, sự kiện thiếu | Đã có | Cuối 4-segments.md |
| AI Support Log | Đã có | AI_SUPPORT_LOG.md |
| Thông tin học viên | Chờ điền | Họ tên và GitHub trong TEAM.md |
| Đưa bài lên main | Đã push | Commit 1f030a1; các cập nhật sau đó cần kiểm tra trạng thái riêng |
| Nộp link LMS | Chưa xác nhận trong quy trình Git | Push GitHub không tự xác nhận nội dung đã nộp trên LMS |

Nhãn “đã có” xác nhận có nội dung / artifact, không mặc định coach đã chấp nhận cách làm hoặc đã qua gate. Dữ liệu gốc không sửa; báo cáo không trích dài chữ người học.
