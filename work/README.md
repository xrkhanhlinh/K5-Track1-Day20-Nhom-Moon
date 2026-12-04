# Bài phân tích Preclass · Nhóm Moon

**Kết luận:** có hành vi nhận giá trị nhưng chưa đủ chứng cứ đo mức hiểu bài trước buổi lớp. Đề xuất tiếp tục pilot AI có kiểm tra hiểu độc lập, đồng thời sửa trả lời sai nhu cầu.

## Đọc bài theo thứ tự

1. [Hiểu sản phẩm](1-product.md).
2. [Metric, năm ngã rẽ và đối chiếu](2-metrics-dashboard.md).
3. [Dashboard PNG](dashboard/dashboard.png) · [HTML offline](dashboard/dashboard.html).
4. [Bộ nhãn B](3-labeling/codebook-B.md) · [Prompt](3-labeling/prompt.md) · [Agreement](3-labeling/agreement.md) · [300 nhãn AI](3-labeling/labels.csv).
5. [Phân nhóm, bốn pro user và trả lời sếp](4-segments.md).
6. [AI Support Log](AI_SUPPORT_LOG.md) · [Bảng kiểm yêu cầu](SUBMISSION_CHECKLIST.md) · [Gợi ý bảo vệ](DEFENSE.md).
7. [Xác nhận rà soát của nhóm](REVIEW_NOTES.md): duyệt 30 / 300 nhãn và kết quả kiểm tay 9/10; nguồn máy đọc được ở `review-confirmations.json`.

## Tạo lại kết quả

Python 3.10+; tính số không cần thư viện bên ngoài. Chạy từ thư mục gốc:

```powershell
python work/scripts/analyze.py
python work/scripts/finalize_labels.py
python work/scripts/build_reports.py
python work/scripts/build_dashboard.py
python work/scripts/verify.py
python work/scripts/render_dashboard.py
```

`analyze.py` đọc data gốc nhưng chỉ ghi trong work/. Nhãn AI đã đóng băng được giữ trong CSV với ID; finalize_labels kiểm ID và tổng hợp, **không chạy lại model**. Muốn tái tạo phán đoán cần gắn lại theo prompt, lưu model và so trên gold độc lập. Chrome / Edge cần có để chụp PNG; môi trường hạn chế có thể cần quyền chạy trình duyệt.

## Đọc số chính

Kỳ 17–30/11/2026: 314 active; 109 người có video ≥80%; 79 người có chat ngoài mẫu có sẵn; 25 người viết sổ. Retention W1 113/520 theo cohort đủ quan sát. North Star proxy cùng bài: 8 người ở 24–30/11, tuần trước 5. Mọi tỷ lệ và giới hạn đều được định nghĩa trong Chặng 2.

## Bằng chứng cần bổ sung để xác nhận hết gate

- Họ tên / GitHub theo tài khoản nộp LMS.
- Ảnh hỏi và trả lời Snoop thực tế trên app; không thay bằng ảnh log.
- Nhãn chốt của phiếu 30 và mẫu 300 đã được nhóm duyệt. Hai lượt gắn độc lập và thực nghiệm model trước / sau trên holdout sạch vẫn chưa có; xem giới hạn ở agreement.md.
- Nhóm đã xác nhận kiểm tay 9/10 cặp; cần quy đổi P07–V03 sang mã gốc để truy nguyên cặp lệch và lưu dấu vết xử lý.

Đề bài gốc, docs/ và data/ được giữ nguyên. Những phần chưa có bằng chứng không được đánh dấu đã qua gate; không giả danh người gắn nhãn hay tạo ảnh trải nghiệm.
