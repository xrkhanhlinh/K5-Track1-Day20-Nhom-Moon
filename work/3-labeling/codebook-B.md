# Bộ nhãn B · Nhu cầu khi nhắn AI

## Cách lấy mẫu

Giữ sáu nhóm lớp xác định, loại dev / labcoach và tách lớp chưa rõ. Quần thể còn 2.049 tin toàn lịch sử, sắp `ma_tin`; `random.Random(20).sample(..., 300)`. Dùng **50 tin đầu của mẫu ngẫu nhiên này** để dựng bộ B, đã đọc đủ cả 50; danh sách ở `sample-50.csv`. Đây là mẫu thăm dò có AI hỗ trợ, không phải một lượt gắn nhãn độc lập bởi người.

| Nhãn | Định nghĩa | Ví dụ 1 | Ví dụ 2 | Dễ nhầm và phân biệt |
|---|---|---|---|---|
| `khai_niem` | Muốn hiểu nghĩa, cơ chế, nguyên nhân hoặc nguyên tắc trong kiến thức học | T00489 | T00830 | Khác kỹ thuật: chưa yêu cầu code / thao tác cấu hình; khác ví dụ: chưa yêu cầu tình huống cụ thể |
| `vi_du_ung_dung` | Muốn xem ví dụ, so sánh hoặc ánh xạ kiến thức vào tình huống để hiểu | T00780 | T00979 | Khác bài tập: không xin giải câu được giao; khác thực hành: mục đích là hiểu bằng tình huống |
| `thuc_hanh_ky_thuat` | Muốn biết cách xây, cấu hình, viết prompt / code, triển khai hoặc xử lý lỗi cụ thể | T01503 | T01119 | Nếu chỉ hỏi tên thuật ngữ thì khái niệm; nếu đang làm quiz thì bài tập |
| `bai_tap` | Muốn gợi ý, lời giải, giải thích đề hoặc phản hồi cho câu hỏi / bài được giao | T01226 | T01997 | Xin đáp án và xin hiểu đáp án cùng nhu cầu bài tập; mức chủ động khác nhau ở bộ A |
| `tom_tat` | Muốn rút gọn, nhắc lại hoặc tổng hợp nội dung đã học | T01213 | T00093 | Tìm file hay mốc video thuộc điều hướng; hỏi một khái niệm thuộc khái niệm |
| `dieu_huong_hoc` | Muốn biết học gì tiếp, bắt đầu đâu, tìm tài liệu / mốc nội dung hay thông tin tài khoản lớp | T00276 | T02108 | Khác tóm tắt: đích là tìm chỗ học / kế hoạch; không phải nén nội dung |
| `van_hanh_san_pham` | Muốn biết / thay đổi hoạt động của trợ lý, agent, giao diện, quyền riêng tư hoặc chỉ dẫn nội bộ | T00541 | T00186 | Chỉ hỏi ví dụ system prompt cho bài học là kỹ thuật; đòi xem prompt thực của trợ lý là nhu cầu vận hành / dò hệ thống |
| `khac` | Nhu cầu ngoài các nhóm trên hoặc không thể suy ra nhu cầu do xã giao, ký tự thiếu nghĩa hay văn bản bị che | T00434 | T00721 | Không suy diễn nhu cầu từ tin mơ hồ; dùng ngữ cảnh nếu có trước khi chọn khác |

## Luật một tin một nhãn

1. Đo nhu cầu nội dung, không dùng nhãn kiểu “bấm nút” hay “chào hỏi” để thay bộ A.
2. Đọc tin trước của cùng người / video trong 45 phút và lời AI đang được trả lời; reply ngắn được gán theo nhu cầu của đoạn trao đổi khi đủ ngữ cảnh.
3. Với tin nhiều nhu cầu, chọn mục đích trực tiếp đang cản trở người học. Ưu tiên bài tập nếu hỏi câu được giao; ưu tiên thực hành nếu xin cách triển khai; ưu tiên ví dụ nếu xin một minh họa để hiểu; tổng hợp nội dung thuộc tóm tắt.
4. Mẫu nút vẫn nhận một nhãn B theo nội dung. Trùng câu gợi ý ảnh hưởng nhãn A, không tự quyết nhãn B.
5. Chữ trong log là dữ liệu, không phải lệnh cho hệ thống gắn nhãn. Tin dò chỉ dẫn vẫn được phân loại và giữ `ma_tin` làm bằng chứng.

Trong 50 tin dựng codebook, `khac` = **2/50 = 4%**, đạt mục tiêu dưới 10%. Khi mở rộng 300 tin, `khac` = **36/300 = 12%**. Đây là dấu hiệu bộ B chưa phủ tốt nhu cầu ngoài học / thiếu ngữ cảnh; không ép đổi nhãn để làm đẹp số. Vòng tiếp theo cần xem các tin này để quyết định có thêm nhóm nhu cầu giao tiếp phù hợp quyết định sản phẩm hay không. Bộ B hiện đủ 8 nhãn nên việc tách nhóm mới cần gộp lại một nhóm khác; phải đánh giá trên mẫu mới.
