# AI Support Log

| Chặng | AI hỗ trợ gì | Lỗi / thiếu được phát hiện khi đối chiếu | Cách sửa / giới hạn còn lại |
|---|---|---|---|
| 1 | Đọc đề, map hành vi với event, đề xuất core action | Dễ lấy AI đã trả lời hay mở video làm giá trị; không có ảnh trải nghiệm | Dùng proxy tự giải thích; ghi rõ ảnh thực tế chưa có, không dựng ảnh |
| 2 | Viết code đọc 8 CSV, tính KPI và dashboard | Ended khác coverage: 21 cặp ended dưới 80%, 80 cặp đủ 80% không ended; cộng đoạn làm 347 cặp >100% | Hợp đoạn, chặn theo độ dài, giữ số hai phương án; kiểm endpoint độc lập |
| 2 | Lọc tài khoản, retention / activation | Ngày tạo hàng loạt không phải first use; file ghi khác mốc; chưa có cờ UAT | Dùng first-observed có ghi left censoring; loại thiếu kỳ theo dõi; tách lớp chưa rõ, không tự gán là UAT |
| 2 / 4 | Tách câu có sẵn và phân nhóm | Chỉ bắt tiền tố bỏ sót câu trùng gợi ý: 82→79 người ngoài mẫu, 20→18 người chủ động | Thêm kiểm trùng nguyên văn; ghi nghi chép, không khẳng định gõ hay dán |
| 3 | Đọc ngữ cảnh và gắn 300 tin, 30 dự đoán đánh giá, 55 tin pro | Nhãn AI ban đầu T01293 / T01366 / T01243 bỏ sót gợi ý chép nguyên; baseline nhầm reply với đáp ngắn | Lưu nhãn trước / sau và lý do; 70% chỉ là baseline-vs-AI, không phải accuracy theo người |
| 3 | Dựng 8 nhãn nhu cầu từ 50 tin | Khác ở mẫu dựng là 4% nhưng ở 300 tin là 12%; 3 ID trùng phiếu đánh giá | Báo độ phủ suy giảm; không ép nhãn để đẹp số; không gọi nửa sau là holdout sạch |
| 2 | Ghi nhận kiểm tay của nhóm | Nhóm xác nhận khớp 9/10; mã lệch P07–V03 do đoạn xem lặp | Lưu nguồn xác nhận; cần mã HV / video để truy log; tách kiểm tay 9/10 khỏi kiểm thuật toán 10/10 |
| 3 | Cập nhật nhãn sau rà soát | Người dùng xác nhận hai thành viên đã chốt cả 30 và 300 nhãn AI | Điền 30 nhãn chốt, lưu SHA-256 bản duyệt; báo 30/30 nhất quán sau duyệt, không gọi là accuracy độc lập |
| 4 | Đọc bốn hồ sơ và chấm 20 câu trả lời | Hỏi nhiều có thể vì AI lặp đáp án / từ chối nhầm; reply nhiều vẫn phần lớn đáp ngắn | Dẫn ID từ ít nhất hai người, rubric minh bạch; không suy ra toàn bộ AI đúng hay sai từ 20 lượt |
| Dashboard | Tạo HTML offline và PNG đủ ba phần | Lần chụp đầu bị sandbox chặn Chrome khởi động | Chụp headless với quyền chạy cần thiết; đã xem ảnh và kiểm đủ A/B/C; HTML chỉ chứa tổng hợp |

**Công cụ / model:** Codex gắn nhãn trực tiếp trong phiên; không có model ID chi tiết được runtime cung cấp. Python standard library tính số, Chrome headless chụp dashboard. Không gọi API model bên ngoài; không đưa chữ người học vào nguồn dashboard hay báo cáo công khai.

**Nguồn kiểm chứng:** `results/source-manifest.json`, `results/verification.json`, `results/video-audit.csv`, `review-confirmations.json`, `3-labeling/model-annotations.csv` so với `labels.csv`, và các ID trong `4-segments.md`. Nhóm đã duyệt 30 / 300 nhãn AI; điểm chất lượng phản hồi vẫn là đánh giá AI cần người rà soát. Chốt nhãn và kiểm đúng phép đếm không chứng minh kết luận học tập đúng.
