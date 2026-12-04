# Bài phân tích Preclass · Nhóm Moon

**Học viên:** Nguyễn Thị Khánh Linh · **Mã học viên:** 2A202603845

## Nội dung bài nộp

- [Thông tin học viên](TEAM.md) · [Kết quả tổng hợp](KET_QUA.md).
- [Chặng 1 · Hiểu sản phẩm](1-product.md).
- [Chặng 2 · Metric và đối chiếu](2-metrics-dashboard.md).
- [Dashboard PNG](dashboard/dashboard.png) · [HTML offline](dashboard/dashboard.html).
- Chặng 3: [Bộ nhãn B](3-labeling/codebook-B.md) · [Prompt](3-labeling/prompt.md) · [Agreement](3-labeling/agreement.md) · [Nhãn](3-labeling/labels.csv).
- [Chặng 4 · Phân nhóm và trả lời sếp](4-segments.md).
- [AI Support Log](AI_SUPPORT_LOG.md) · [Bảng kiểm yêu cầu](SUBMISSION_CHECKLIST.md).

## Tạo lại kết quả

Python 3.10+, chạy từ thư mục gốc:

```powershell
python work/scripts/analyze.py
python work/scripts/finalize_labels.py
python work/scripts/build_reports.py
python work/scripts/build_dashboard.py
python work/scripts/render_dashboard.py
python work/scripts/verify.py
```

Tính toán dùng Python standard library; chụp dashboard cần Chrome / Edge. Nhãn AI trong CSV đã đóng băng; `finalize_labels.py` kiểm tra và tổng hợp, không gọi lại model. Dữ liệu gốc được giữ nguyên, nguồn dashboard chỉ chứa số tổng hợp.
