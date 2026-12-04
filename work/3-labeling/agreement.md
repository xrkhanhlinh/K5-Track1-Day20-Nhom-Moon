# Chặng 3 · Độ khớp, nhầm lẫn và độ tin cậy

## Phạm vi đã thực hiện

- Quần thể sau lọc: 2.049 tin toàn lịch sử; mẫu 300 không hoàn lại, seed 20, thứ tự và ID lưu tại `sample-300.csv`.
- Bộ B dựng từ 50 tin đầu của mẫu; 300 tin gắn bằng Codex theo ngữ cảnh, đầu ra `labels.csv`, không chứa chữ người học.
- Có dự đoán AI cho 30 tin ở `eval-model.csv`, nhãn toàn bộ 55 tin của 4 pro user ở `pro-labels.csv` và 20 lượt chấm phản hồi AI ở `ai-answer-review.csv`.
- Người dùng xác nhận hai thành viên đã duyệt và chốt cả phiếu 30 tin và mẫu 300 vào ngày 04/12/2026. `hand-labels.csv` đã có 30 nhãn chốt theo các dự đoán được chấp nhận; nguồn xác nhận và SHA-256 bản được duyệt ở `review-confirmations.json`.
- Hai cột nhãn cá nhân độc lập giữ trống vì chưa có kết quả gắn riêng trước khi xem AI được cung cấp. Nhãn chốt sau rà soát được phân biệt với nhãn tay độc lập theo thiết kế của đề.

## Agreement nào đã đo được?

| So sánh | Số | Diễn giải |
|---|---|---|
| Người với người trước khi chốt | N/A · chưa có hai lượt độc lập | Hai thành viên đã cùng chốt nhãn cuối; chưa tính được mức đồng thuận trước đó |
| Baseline quy tắc với nhãn chốt | 21/30 = 70,00% | So với nhãn được nhóm chấp nhận sau khi xem AI; baseline không phải model v1 |
| Model v2 với nhãn chốt | 30/30 = 100,00% | Mức nhất quán với kết quả được duyệt; không phải accuracy trên gold độc lập |
| Model v1 với gold độc lập | N/A | Chưa lưu lượt model v1 hay tập nhãn độc lập |
| Baseline quy tắc với nhãn AI ngữ cảnh | 21/30 = 70% | Chỉ là mức nhất quán hai cách gắn; không phải accuracy |
| Phủ mẫu chính | 300/300 ID duy nhất | Không bỏ tin khó hoặc tin có chỉ dẫn trong log |

Mức 100% nhất quán với nhãn chốt là hệ quả của việc nhóm duyệt và chấp nhận các nhãn AI hiện có; không dùng nó để suy ra model chính xác 100% trên dữ liệu mới. Không báo kappa người-người khi thiếu hai lượt gắn độc lập trước khi chốt. Mức 70% của baseline thể hiện khác biệt với nhãn cuối được nhóm duyệt.

## Bảng nhầm lẫn với nhãn chốt sau rà soát

Hàng là nhãn chốt của nhóm, cột là dự đoán v2 đã được chấp nhận; phạm vi 30 tin. Ma trận nằm trên đường chéo do quy trình duyệt, không phải một đánh giá mù.

| Nhãn chốt / model v2 | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 8 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Bảng nhầm lẫn giữa hai cách gắn

**Hàng là nhãn AI theo ngữ cảnh, cột là baseline quy tắc. Hàng không phải chân lý.**

| AI ngữ cảnh / baseline | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| ngoai_bai | 0 | 1 | 0 | 1 | 2 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 3 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba lỗi baseline phát hiện qua đối chiếu codebook

| Mã tin | Baseline | AI ngữ cảnh | Vì sao đổi |
|---|---|---|---|
| T00858 | dap_ngan | ngoai_bai | Tin reply nhưng xin đi chơi; kiểu reply không quyết định mục đích học |
| T00975 | dap_ngan | hoi_sau | Reply xin nói rõ câu hỏi AI; cần lời AI đang được trả lời để hiểu |
| T01544 | tu_hoi | bam_nut | Trùng nguyên văn câu gợi ý đã thấy ở mẫu nút; ghi nghi chép, không biết chắc nguồn gõ |

Ba lỗi nhãn AI ban đầu được sửa sau đối chiếu quy tắc 10: T01293, T01366, T01243. Cả ba ban đầu là `tu_hoi`, nhưng trùng nguyên văn gợi ý trong log nên bản cuối là `bam_nut`. So được `model-annotations.csv` với `labels.csv`; không dùng sửa lỗi này để tuyên bố accuracy tăng trên tập chưa xem.

## Quy trình 15 / 15 và phần đánh giá còn thiếu

`finalize_labels.py` đã tính đối chiếu với 30 nhãn chốt được nhóm duyệt, đồng thời ghi `human_gold_n = 0` vì chưa có gold độc lập. Muốn bổ sung phần đánh giá độc lập theo đề:

1. Người học gắn độc lập 30 tin trên phiếu theo đề; ghi đúng người gắn, không thay cột người bằng AI.
2. Dùng 15 ID đầu sửa prompt; đóng băng phiên bản và dự đoán trước khi xem gold của tập đánh giá.
3. Đánh giá 15 ID sau chỉ khi chúng chưa được dùng sửa luật; phiên hỗ trợ này đã đọc cả 30 và mẫu chính trùng 3 ID (T00186, T00866, T01376), nên **không chứng nhận holdout sạch** cho kết quả hiện tại.
4. Muốn báo khả năng tổng quát hóa đáng tin cần một mẫu đánh giá mới độc lập; tách kết quả thăm dò hiện tại khỏi kết quả ấy.

Đã có mức nhất quán và confusion matrix với nhãn chốt sau rà soát. Phần còn thiếu so với thiết kế Gate 3 là hai lượt gắn riêng, model v1 thực chạy và đánh giá trước / sau trên dữ liệu độc lập; không đồng nhất baseline quy tắc với model v1.

## Phân bố nhãn và giả thuyết H3

| Nhãn A | Số tin | % mẫu 300 |
|---|---|---|
| coc_loc | 27 | 9,00% |
| ngoai_bai | 26 | 8,67% |
| bam_nut | 86 | 28,67% |
| dap_ngan | 35 | 11,67% |
| tu_hoi | 85 | 28,33% |
| hoi_sau | 33 | 11,00% |
| neu_y_rieng | 8 | 2,67% |

Hỏi sâu + nêu ý riêng = 41/300 = 13,67%; riêng nêu ý riêng 8/300 = 2,67%. Có 53/300 tin cộc lốc hoặc ngoài bài. Tin bấm nút / nghi chép chiếm 86/300 = 28,67%. Tỷ lệ này thuộc mẫu toàn lịch sử sau lọc, không phải chính xác tỷ lệ trong 581 tin của kỳ KPI.

**H3:** trong mẫu có 6/34 tin reply mang nhãn ý riêng (17,65%), so với 2/266 tin không phải reply (0,75%). Có tín hiệu mô tả phù hợp H3 nhưng số tin ý riêng ít, cùng người có thể góp nhiều tin, nhãn được duyệt sau khi xem AI và tương tác không được gán ngẫu nhiên; không suy ra tác động nhân quả hay mức độ của từng người. Việc nhiều reply vẫn là đáp ngắn được thấy rõ ở hồ sơ HV8B9262.

**Bộ B:**

| Nhu cầu | Số tin |
|---|---|
| vi_du_ung_dung | 41 |
| bai_tap | 31 |
| khai_niem | 102 |
| thuc_hanh_ky_thuat | 37 |
| tom_tat | 20 |
| van_hanh_san_pham | 20 |
| dieu_huong_hoc | 13 |
| khac | 36 |

`khac` ở 50 tin dựng codebook là 4%, ở 300 tin là 12%; ghi nhận phạm vi chưa phủ thay vì ép phân loại để đạt ngưỡng. Thẻ AI của dashboard dùng người có tin **ngoài mẫu có sẵn**, chưa gọi là người học sâu; tổng adoption AI gồm cả nút vẫn báo riêng để đối chiếu.
