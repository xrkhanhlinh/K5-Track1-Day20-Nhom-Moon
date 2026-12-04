# Chặng 2 · Đo và dựng dashboard

## Phạm vi, quy tắc và cách chạy

- Kỳ so sánh ba tính năng: **17–30/11/2026**, hai đầu ngày đều tính, giờ Việt Nam. Không lấy dữ liệu trước khi Sổ hiểu bài ra mắt để làm mẫu số adoption sổ.
- Tập chính: sáu nhóm lớp xác định, 2036 tài khoản; 314 người có dấu vết trong kỳ. `06` và thẻ ôn tự hiện không tự tạo active; không coi AI nói là người học hành động.
- Lịch sử activation / retention: từ 07/10 đến 30/11, khi video và AI classmate đã bắt đầu ghi. Tên đúng là **lần đầu quan sát trong cửa sổ**, có left censoring; không mặc định là ngày mới dùng lần đầu.
- Code: `python work/scripts/analyze.py`; đầu ra `results/summary.json`, bảng CSV, manifest SHA-256; định nghĩa được viết trong code và báo cáo để kiểm lại.

## Bộ 8 metric

| # | Metric | Kết quả | Luật / nguồn | Loại | Lý do chọn |
|---|---|---|---|---|---|
| 1 | Activation quan sát 7 ngày | 166/534 = 31,09% | Lần đầu trong cửa sổ đủ theo dõi có video ≥80% hoặc một reviewed; 02/04/05/07/08 làm mốc bắt đầu, 03/04 và 08 làm sự kiện giá trị | Proxy outcome; không phải activation thật suốt đời tài khoản | Loại tài khoản tạo hàng loạt làm mốc sai |
| 2 | Người có video đạt ≥80% | 109/314 = 34,71% | 03.do_dai_giay; 04.cac_doan_da_xem; hợp theo người × video trong kỳ | Proxy tiếp xúc nội dung | Tách khỏi sự kiện tới cuối |
| 3 | Dùng AI ngoài mẫu có sẵn | 79/314 = 25,16% | 05.cau_hoc_vien_viet; bỏ mẫu nút và câu trùng nguyên văn gợi ý | Output; chưa loại tin ngoài bài | Gần mức chủ động hơn tổng tin; có đối chiếu nhãn mẫu |
| 4 | Viết Sổ hiểu bài | 25/314 = 7,96% | 07.hoc_vien_viet không trống và tao_luc_vn trong kỳ | Proxy outcome; chỉ báo sớm North Star | Có bản tự giải thích thay cho mở tab |
| 5 | Engagement theo ngày | 195/314 = 62,10% | ≥2 ngày lịch có dấu vết từ 02/04/05/07/08 trong 14 ngày | Output | Độ đều khác số phiên |
| 6 | Retention tuần 1 | 113/520 = 21,73% | Có hành động học ở ngày 7–13 từ ngày hoạt động đầu tiên quan sát từ 07/10 | Output; duy trì hành vi | Tách người chưa đủ kỳ theo dõi |
| 7 | North Star proxy | 8 người tuần 24–30/11; tuần trước 5 | Cùng tuần và cùng ngay_hoc: một video ≥80% + một so_hieu_bai_reviewed; nối 03/04 ↔ 08 theo người và ngày học | Proxy outcome; chưa phải hiểu bài được chứng minh | Kết hợp tiếp xúc và tự giải thích, không thưởng số tin |
| 8 | Guardrail chậm >10 giây | 1/581 = 0,17% | 05.do_tre_ms >10000 / các tin có độ trễ; p95 5,732s | Output / chất lượng phục vụ | Không đổi trải nghiệm lấy nhiều lượt sử dụng; bổ sung kiểm định tính đúng |

“Proxy outcome” là hành vi gần giá trị, không phải điểm hiểu bài. Log hiện chưa đủ để có một metric outcome học tập trực tiếp. North Star thật nên là số người vượt kiểm tra hiểu độc lập trước buổi lớp; chỉ số 7 là phương án đo tạm khả thi. Không đánh đồng nhãn `neu_y_rieng` với câu trả lời đúng kiến thức.

**Activation:** mốc bắt đầu là ngày hoạt động đầu tiên quan sát từ 07/10; sự kiện là video ≥80% hoặc nhận xét sổ; khung ngày 0–6. Hợp đoạn video **chỉ trong 7 ngày đó**, không lấy lượt xem sau ngày thứ 6 để làm đẹp activation. 54 người chưa đủ 7 ngày bị loại khỏi mẫu số. Người có lịch sử trước 07/10 có thể đã nhận giá trị từ trước; đây là tỷ lệ theo cửa sổ quan sát, không phải onboarding conversion chính xác.

**Retention đủ 6 thành phần:**

1. **Ai:** tài khoản lớp xác định, có hoạt động từ 07/10; không gồm dev, coach, lớp chưa rõ.
2. **Mốc:** ngày lịch hoạt động đầu tiên quan sát từ 07/10, không dùng ngày tạo tài khoản.
3. **Quay lại:** có đoạn video phát không trống, tin ngoài mẫu có sẵn hoặc bản viết sổ có nội dung. Đăng nhập, mở màn, hiển thị lời AI không đủ.
4. **Nhịp:** tuần 7 ngày theo tuổi cohort, không tuần lịch.
5. **Kỳ:** W1 = ngày 7 đến 13 kể từ mốc; ngày 0–6 là tuần đầu.
6. **Mẫu số:** 520 người có mốc không muộn hơn 17/11, đủ quan sát hết ngày 13 đến 30/11. 68 người còn lại chưa đủ kỳ, không tính là churn. Tử số 113.

Một ngày có nhiều phiên vẫn là một ngày; một phiên qua nhiều ngày không tự tạo ngày hoạt động mới nếu không có dấu vết. Hành vi quay lại còn tính một số tin ngoài bài vì chưa gắn toàn bộ lịch sử; đây là giới hạn của proxy, không khẳng định chất lượng học.

## Ba giả thuyết làm việc

Đây là phân tích thăm dò, không phải giả thuyết đăng ký trước hay thử nghiệm ngẫu nhiên.

1. **H1:** người có tin ngoài mẫu thường có ít nhất một video đạt ngưỡng nhiều hơn người còn lại, vì chủ động giải vướng giúp tiếp tục học.
2. **H2:** người viết sổ có trung vị số ngày hoạt động cao hơn, vì tự giải thích tạo lý do quay lại.
3. **H3:** trả lời bạn học AI thường đi kèm nhiều ý riêng hơn tin hỏi thông thường. Kiểm bằng mẫu 300 tin toàn lịch sử và đọc 4 hồ sơ; không dùng nhãn mẫu để xếp toàn bộ người học.

## Làm sạch và giới hạn nhận diện tài khoản

Loại 5 tài khoản `dev` và 21 `labcoach-k3` theo vai trò nhóm. Tách 53 tài khoản `(không ghi)` khỏi tập chính vì chưa xác nhận được lớp; **không gọi họ là test chỉ vì thiếu tên**. Giữ 2A, 2B, 3A, 3B và hai nhóm AI20K; không kết luận 3A / 3B là UAT chỉ từ tên hoặc có tin thử AI. Có hành vi dò hệ thống trong log nhưng đó chưa phải bằng chứng định danh tài khoản nội bộ. Data không có cột UAT hay nhật ký quản trị, nên chưa bảo đảm loại hết UAT; cần đội sản phẩm xác nhận mapping vai trò.

| Phương án lọc | Tài khoản | Active 17–30/11 | Tin chat | Người có video ≥80% | Tỷ lệ / active |
|---|---|---|---|---|---|
| Không lọc | 2115 | 318 | 584 | 110 | 34,59% |
| Bỏ dev + labcoach | 2089 | 317 | 582 | 109 | 34,38% |
| Lớp xác định (chọn) | 2036 | 314 | 581 | 109 | 34,71% |

Trong toàn lịch sử, 1362/2036 tài khoản lớp xác định không có dấu vết từ các nguồn đang có. Đây là **không quan sát thấy**, không chứng minh chưa từng dùng trước thời điểm tracking. 2A có 0/148 hoạt động quan sát được; 2B chỉ 1/148. Dùng toàn bộ tài khoản làm mẫu số sẽ trộn “được tạo trong danh sách” với “có cơ hội sử dụng”.

**Kiểm chất lượng:** 130 video có 6 thiếu độ dài; đánh dấu coverage là thiếu, không gán 0, không lấy trung bình độ dài thay thế. Kỳ 17–30/11 có 0 cặp thiếu độ dài. Khoảng trống ở các cột sự kiện thường là “không áp dụng”, không phải số 0. Ở 06, vị trí video trống 16416/16577; không dùng cột này vẽ mật độ câu hỏi. Biểu đồ AI dùng 05 và có 483/581 tin đủ vị trí. Bảng đầy đủ ở `results/source-manifest.json`.

## Năm ngã rẽ: có số theo hai phương án

| # | Chọn | Số theo cách chọn | Phương án đối chiếu | Số đối chiếu | Vì sao |
|---|---|---|---|---|---|
| N1 · lọc | Chỉ lớp xác định | 314 active; 109/314 = 34,71% | Không lọc | 318 active; 110/318 = 34,59% | Vai trò dev / coach không đại diện người học; lớp chưa rõ báo riêng |
| N2 · active và thời gian | Hợp dấu vết 02/04/05/07/08 trong 17–30/11 | 314 | Chỉ 02 trong cùng kỳ | 313 | Một người có hành vi học nhưng không có log phiên; lịch sử tất cả là 674 người, không làm mẫu số cho sổ |
| N3 · xem hết | Hợp đoạn ≥80%, theo người × video | 847/1964 = 43,13% | Có video_ended, cùng cặp và kỳ | 788/1964 = 40,12% | Ended chỉ là tới cuối; khử trùng đoạn tránh đếm xem lại |
| N4 · dùng sổ | Có ít nhất một bản viết không trống | 25/314 = 7,96% | Chỉ mở tab sổ | 113/314 = 35,99% | Viết tạo ra hiện vật học tập; dùng mẫu số active sau ra mắt |
| N5 · quay lại đơn giản | ≥2 ngày hoạt động trong kỳ | 195/314 = 62,10% | ≥2 session_started trong kỳ | 127/314 = 40,45% | Hai phiên cùng ngày không phải quay lại theo nhịp học; W1 là metric cohort riêng |

**Độ nhạy bổ sung:**

- N2: toàn lịch sử có 674 active so với 314 ở 14 ngày cuối. So sánh mẫu số khác khoảng thời gian không nói lên tăng trưởng.
- N3: 3685 lượt mở nhưng 1964 cặp người × video; chọn cặp để lượt mở lại không làm phình mẫu số. Có 21 cặp ended mà dưới 80%, 80 cặp đạt 80% không có ended; cộng thẳng đoạn làm 347 cặp vượt 100%.
- Ngưỡng 50/70/80/90/95% cho số cặp đạt lần lượt 904, 867, 847, 816, 790. Chọn 80% để chấp nhận một phần intro / outro; chưa được hiệu chuẩn theo điểm học.
- N4: cùng 25 người viết, chia cho 2.036 tài khoản chỉ 1,23%; chia cho 314 active là 7,96%. Chuyển đổi từ mở sang viết là 25/113 = 22,12%; các writer đều có log mở trong kỳ.
- AI: chỉ bỏ mẫu nút có tiền tố cho 82 người ngoài mẫu; bổ sung câu trùng nguyên văn gợi ý còn 79. Quy tắc “nghi chép” theo codebook, không khẳng định biết người học đã bấm hay gõ. Tổng chat vẫn là 101 người; không dùng 79 để khẳng định có 79 người học sâu.

## Đối chiếu 10 cặp người × video

Lấy mẫu ngẫu nhiên từ 1.964 cặp đủ độ dài, seed 20. Code chính hợp đoạn theo sort / merge. `verify.py` kiểm lại bằng cách chia tại mọi endpoint, kiểm điểm giữa và cộng độ dài các ô có phát; đây là cách triển khai độc lập với merge. Kết quả kiểm bằng code: xem `results/verification.json`.

| Người | Video | Độ dài (s) | Giây hợp đoạn | Tỷ lệ | Ended | Đạt ≥80% |
|---|---|---|---|---|---|---|
| HVF8A342 | d02-r2-v03 | 174.2 | 174.2 | 100,00% | 1 | 1 |
| HVBD83B3 | d08-r1-v05 | 239.4 | 0 | 0,00% | 0 | 0 |
| HVAB72D7 | d05-r2-v03 | 225.0 | 225.0 | 100,00% | 1 | 1 |
| HVC710AE | d08-r1-v01 | 279.9 | 0 | 0,00% | 0 | 0 |
| HVC3A4A2 | d11-r1-v02 | 151.8 | 89.9 | 59,22% | 0 | 0 |
| HVEA447C | d01-r1-v05 | 276.8 | 86.8 | 31,36% | 0 | 0 |
| HVF8A342 | d02-r2-v01 | 352.7 | 352.7 | 100,00% | 1 | 1 |
| HV233925 | d11-r1-v01 | 245.0 | 0 | 0,00% | 0 | 0 |
| HV2FBEA3 | d13-r1-v06 | 206.3 | 206.3 | 100,00% | 1 | 1 |
| HVA9758D | d10-r2-v02 | 218.0 | 218.0 | 100,00% | 1 | 1 |

Khoảng hợp đoạn cụ thể của mẫu tự động nằm trong `results/video-audit.csv`. Đối chiếu hai thuật toán khớp 10/10 cặp mẫu và toàn bộ 1.964 cặp đủ độ dài. Đây là kiểm cách triển khai, được báo riêng với kết quả kiểm tay bên dưới.

**Kết quả kiểm tay do nhóm xác nhận ngày 04/12/2026:** đã so thủ công 10 cặp người × video với kết luận đạt ngưỡng 80%; **khớp 9/10 = 90,00%**. Cặp lệch được nhóm đặt mã **P07–V03**; nhóm ghi nhận có đoạn xem lặp khiến thời lượng đánh giá thủ công và kết quả hệ thống chưa đồng nhất. Lưu xác nhận tại `review-confirmations.json`.

Cần quy đổi mã P07–V03 sang `ma_hv` và `video` để mở đúng các event và kết luận bên nào đang cộng trùng. Luật báo cáo là **hợp đoạn duy nhất**, không cộng số giây phát lại để suy ra độ phủ; tổng giây phát và độ phủ nội dung trả lời hai câu hỏi khác nhau. Chưa sửa số KPI chỉ từ mô tả một mã chưa nối nguồn. Chưa xác định mẫu kiểm tay có trùng mẫu seed 20 ở bảng trên không, nên không tự đánh dấu `human_confirmed` cho các ID của mẫu tự động. Chín cặp khớp được báo ở mức tổng theo xác nhận, không tạo thêm mã cặp chưa được cung cấp.

**Phản hồi quan sát từ người học:** những người được xem xét thường chỉ xem video, không ghi chú hay hỏi. Đối chiếu toàn tập trong cùng kỳ cho thấy 201/308 người có log video không có tin chat hoặc bản viết sổ (65,26%); trong nhóm đó 39/201 người có ít nhất một video đạt 80%. Quan sát “chủ yếu xem” phù hợp với dữ liệu, nhưng khác kết luận “xem đủ”. Không có log ghi chú trong sổ cũng không chứng minh người học không ghi chú ngoài app.

## Đối chiếu với AI

Nguồn trả lời: Codex trong phiên hỗ trợ bài này, dựa trên cùng tập dữ liệu; không phải một model / phiên độc lập. Phần kiểm độc lập nằm ở thuật toán và mẫu số, không suy ra chất lượng chỉ vì hai lời giải của cùng AI đồng ý.

**Câu hỏi 1:** “Bao nhiêu % người học xem hết video?”

> Trong 17–30/11/2026, sau lọc lớp xác định, 109/314 người hoạt động (34,71%) có ít nhất một video được phát ≥80% độ dài sau hợp các đoạn trùng. Nếu chia cho 308 người có log video thì là 35,39%; nếu dùng video_ended thì có 104/314 người (33,12%). Các số này đo dấu vết phát, chưa chứng minh hiểu bài.

Số báo cáo chọn 109/314; cách chỉ lấy ended cho 104/314. Chênh 5 người ròng, nhưng ở cấp cặp có lỗi cả hai chiều (21 và 80), nên không chỉ sửa bằng cộng một hằng số. Hai tỷ lệ 34,71% và 35,39% đều tính được nhưng trả lời hai câu hỏi khác nhau vì mẫu số khác.

**Câu hỏi 2:** “Bao nhiêu % người học dùng trợ giảng AI?”

> Trong cùng kỳ và cùng 314 người hoạt động, 101 người có bất kỳ tin chat (32,17%). Bỏ mẫu nút và câu trùng nguyên văn gợi ý còn 79 người (25,16%). Đây là tỷ lệ có tin ngoài mẫu, vẫn bao gồm chào hỏi hoặc ngoài bài; không thể gọi toàn bộ là học chủ động có chất lượng.

Nếu chỉ cần adoption giao diện, dùng 101/314. Nếu cần dấu hiệu ngoài mẫu, dùng 79/314 và ghi rõ còn chào hỏi / ngoài bài. Mẫu nhãn chỉ 300 tin nên không suy ra chính xác số người có tin học sâu trên toàn tập.

## Dashboard và định nghĩa thẻ

![Dashboard đủ ba phần](dashboard/dashboard.png)

Nguồn mở offline: [dashboard.html](dashboard/dashboard.html). Nguồn chỉ chứa số tổng hợp. Phần A có đúng 6 thẻ:

| Thẻ | Số | Tử số / mẫu số và kỳ | Loại |
|---|---|---|---|
| Active | 314 | 314 / 2036 tài khoản lớp xác định; 17–30/11 | Output |
| Có video ≥80% | 34,71% | 109 / 314 active; 17–30/11 | Proxy tiếp xúc |
| Chat ngoài mẫu | 25,16% | 79 / 314 active; 17–30/11; còn tin ngoài bài | Output |
| Viết sổ | 7,96% | 25 / 314 active; 17–30/11 | Proxy tự giải thích |
| W1 retention | 21,73% | 113 / 520 người đủ ngày 0–13; mốc từ 07/10 | Output |
| North Star proxy | 8 | Số người duy nhất; cùng bài có video ≥80% và reviewed trong 24–30/11; tuần trước 5 | Proxy outcome |

Phần B có đường chạm mốc video, mật độ chat theo vị trí / ngày học, người dùng sổ theo ngày và phân bố nhãn AI mẫu. Đường chạm mốc không phải survival curve: tua có thể làm đường không đơn điệu. Phần C so ba nhóm dùng ba tính năng; video không dùng để chia nhóm nên dùng nó làm đối chiếu ngoài định nghĩa nhóm.

## Ba insight và giả thuyết

| Điều thấy | Giải thích có thể | Hành động / kiểm tiếp |
|---|---|---|
| H1: 49/79 người có tin ngoài mẫu có video đạt ngưỡng (62,03%); nhóm còn lại 60/235 (25,53%) | Có tương quan; người vốn tích cực có thể vừa xem vừa hỏi. Không biết chat xảy ra trước hay sau việc hoàn thành | Thử nghiệm ngẫu nhiên gợi ý tự giải thích; không tuyên bố AI làm tăng completion 36,50 điểm |
| H2: 25 người viết sổ và 289 người không viết đều có trung vị 2 ngày hoạt động; 25/113 người mở đã viết | Chưa ủng hộ giả thuyết quay lại đều hơn theo trung vị. Có nút thắt từ mở sang viết; cửa sổ mới 14 ngày | Thử khởi tạo một ý ngắn; đo cohort writer với cửa sổ theo dõi bằng nhau |
| N3: 21 cặp ended dưới 80%; 80 cặp đạt 80% không ended | Tới cuối và phủ đủ nội dung khác nhau; theo dõi event thay coverage làm đổi kết luận | Dùng hợp đoạn; giữ cả hai số và kiểm ngưỡng bằng kết quả hiểu bài |

H3 được đối chiếu ở `3-labeling/agreement.md` và 4 hồ sơ ở `4-segments.md`. Hai thành viên đã duyệt và chốt nhãn AI của mẫu 300 và phiếu 30; đánh giá độc lập chưa xem AI vẫn chưa có, nên kết luận độ sâu cần đọc cùng giới hạn này. Thiếu điểm trước / sau, chất lượng câu trả lời được chấm độc lập và lịch buổi lớp; chưa thể trả lời chắc “hiểu bài trước buổi lớp”.
