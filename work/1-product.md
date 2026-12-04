# Chặng 1 · Hiểu sản phẩm Preclass

## Câu hỏi sản phẩm và phạm vi quan sát

Người học cần nắm ý chính và biết mình đang vướng gì trước buổi lớp. Preclass hỗ trợ bằng video, trợ giảng Snoop / bạn học AI và Sổ hiểu bài. Phân tích dùng bản xuất 30/11/2026, thời gian đã ở giờ Việt Nam; không đổi múi giờ thêm lần nữa.

## Bản đồ dấu vết

| Hành vi cần đối chiếu trên app | File / sự kiện | Cột quan trọng | Nói được gì; giới hạn |
|---|---|---|---|
| Vào lớp học | 02 · view_opened | ma_hv, thoi_diem_vn, man_hinh | Đã mở màn; chưa biết học hay chỉ lướt |
| Mở / xem video | 04 · video_opened; video_segments_flushed; 03 danh mục | video, cac_doan_da_xem, do_dai_giay | Đo phần video đã phát sau khử trùng; không đo chú ý |
| Tua qua câu hỏi | 04 · video_seeked | tua_tu_giay, tua_den_giay, tua_qua_cau_hoi | Biết vượt mốc câu hỏi; không biết người học biết đáp án |
| Hỏi Snoop | 05 · một dòng một lượt chat | ma_tin, cau_hoc_vien_viet, cau_ai_tra_loi, do_tre_ms | Biết nhu cầu và phản hồi; AI trả lời chưa chứng minh đã hiểu |
| Trả lời bạn học AI | 05 ↔ 06 | kieu, dang_tra_loi_loi_ai_ma, loi_ai_ma, ma_hv | Biết có đối đáp; reply ngắn chưa phải kiến tạo; lời AI có thể hiện lại |
| Bấm câu gợi ý trên slide | 05 · mẫu câu do nút sinh | cau_hoc_vien_viet | Phải tách khỏi câu ngoài mẫu; không có cột xác nhận gõ hay dán |
| Viết một ý vào sổ | 07 · bản viết cuối | hoc_vien_viet, y_chinh, module, tao_luc_vn | Có sản phẩm tự giải thích; chỉ giữ bản cuối nên chưa đo mức tiến bộ |
| Nhờ nhận xét / nghe lại | 08 · reviewed; nghe_lai | lan_nho_nhan_xet, y_chinh, so_giay | Có bước luyện lại; nhận xét nhiều lần chưa chắc nội dung đã sửa |

Không nối trực tiếp `05.video` với `03.video`: một bên là tên bản lời giảng, một bên là mã video. So sánh ở mức `ngay_hoc` trước; tránh join nhiều-nhiều làm nhân số tin. Lời AI ở 06 là hiển thị, không phải hành động chủ động của người học. `loi_ai_ma` có thể trùng ở nhiều người / lượt; khi tra reply cần cả người và thời điểm.

## Bằng chứng hỏi Snoop

**Ảnh trải nghiệm trực tiếp:** chưa được cung cấp. Chỉ thêm `work/img/snoop-1.png` sau khi có ảnh hỏi và trả lời thực tế; ảnh log hoặc dashboard không thay thế ảnh trải nghiệm.

Đã kiểm tra trang Preclass qua trình duyệt: hiện hiển thị màn hình đăng nhập, chưa có phiên đăng nhập để thao tác học và chụp hỏi–đáp. Không dùng ảnh màn hình đăng nhập thay bằng chứng trải nghiệm Snoop.

**Đối chiếu bằng log có sẵn:** T01763 hỏi định nghĩa ticket, nhưng AI trả lời giới hạn phạm vi. T01764 hỏi lại cùng ý và nhận được định nghĩa. Đây là bằng chứng về phản hồi chưa phù hợp nhu cầu; chưa thể kết luận người học hiểu hay không sau lượt hai. T01884 cũng hỏi ICC nhưng bị chuyển sang yêu cầu chọn phương án. Những trường hợp này giải thích vì sao chỉ đếm số câu AI trả lời dễ đánh giá quá cao giá trị.

## Core Action Card

**Core job:** chuẩn bị đủ hiểu biết để theo kịp và tham gia buổi lớp, đồng thời xác định phần cần hỏi thêm.

| Phạm vi | Core action: ai · làm gì · đối tượng · xong khi nào | Core value event / proxy hiện có | Vì sao vượt quá thao tác |
|---|---|---|---|
| Cả Preclass | Người học tự giải thích một ý sau học; sửa được điểm chưa đúng | Mục tiêu: kiểm tra hiểu bài đạt; hiện chỉ có video ≥80% và bản viết được nhận xét cùng ngày học | Gắn hoạt động với việc tạo ra giải thích; chưa có điểm hiểu độc lập |
| Video | Người học tiếp nhận phần chính của một video; phát ≥80% độ dài duy nhất | Hợp các đoạn đã phát / độ dài ≥80% cho cặp người × video | Tốt hơn mở video hoặc chạy đến cuối; vẫn chỉ là proxy tiếp xúc |
| Trợ giảng AI | Người học nêu vướng mắc và tự giải thích / vận dụng lại được sau phản hồi | Hiện đo câu hỏi tiếp và ý riêng bằng nhãn A; thiếu kiểm tra hiểu sau trả lời | Nhận câu trả lời chưa phải hoàn tất công việc học |
| Sổ hiểu bài | Người học viết lại ý bằng lời mình và nhận phản hồi để sửa | 07 có bản viết không trống; 08 có reviewed cùng người và ngày học | Có hiện vật học tập; mở tab không đủ và nhận xét không phải điểm chuẩn |

## Nhịp tự nhiên và nhịp đo

Chọn **tuần 7 ngày** cho báo cáo giá trị và retention; giữ số ngày hoạt động trong tuần / kỳ để đọc độ đều. Đây là lựa chọn vận hành từ log, không khẳng định đã biết lịch lớp.

Trong 17–30/11 có 314 người hoạt động; trung vị 2 ngày. Có 195/314 người xuất hiện ≥2 ngày (62,10%). Ngày 27/11 có 119 người hoạt động, ngày 21/11 có 34; hành vi không rải đều. Trong các khoảng giữa hai ngày hoạt động liên tiếp, 275 khoảng dài một ngày nhưng cũng có 71 khoảng hai ngày và 53 khoảng ba ngày. Vì vậy DAU hữu ích để xem nhịp tăng giảm, chưa đủ làm thước đo giữ chân chính.

**Giới hạn:** không có lịch buổi lớp hay deadline từng module, nên chưa chứng minh được người học học trước giờ lớp. Kiểm tra trực tiếp trên app và ảnh Snoop vẫn cần bổ sung để xác nhận phần trải nghiệm của Gate 1.
