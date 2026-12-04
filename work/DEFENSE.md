# Gợi ý bảo vệ 5 phút

## Mở đầu khoảng 30 giây

Mục tiêu là đo người học nhận giá trị, không chỉ app bận. Trong 17–30/11 có 314 người hoạt động sau lọc. 109 người có video phát ít nhất 80%, 25 người viết sổ. Chưa có điểm hiểu độc lập, nên kết luận chưa đủ chứng cứ khẳng định hiểu bài tăng; đề xuất pilot có kiểm tra trước / sau.

## Các câu có thể được hỏi

**109 từ đâu?** File 03 lấy độ dài, file 04 lấy đoạn đã phát. Hợp đoạn theo người × video trong kỳ, chia độ dài, ngưỡng 80%; đếm người duy nhất có ít nhất một cặp đạt. Có 847/1964 cặp đạt, tương ứng 109/314 active. Nếu chỉ lấy ended có 104 người; 21 cặp ended thiếu coverage và 80 cặp đủ coverage không ended.

**Vì sao không chia cho 2.115?** Có tài khoản nội bộ, lớp chưa rõ và rất nhiều tài khoản không có hoạt động quan sát được. Tập lớp xác định còn 2.036; KPI hành vi chia cho 314 active cùng kỳ. Tỷ lệ active trên danh sách vẫn có 314/2036 để đọc phạm vi tiếp cận.

**25% dùng AI nghĩa là gì?** Chính xác 79/314 = 25,16% có tin ngoài mẫu có sẵn, chưa loại chào / ngoài bài. Nếu gồm mọi chat là 101/314 = 32,17%. Không lấy mẫu nhãn để tuyên bố chính xác bao nhiêu người học sâu toàn tập.

**Retention 21,73% tính thế nào?** Ngày đầu quan sát từ 07/10; có hành động học ở ngày 7–13; mẫu số 520 người đủ 14 ngày đến 30/11. Loại 68 người chưa đủ kỳ. Đây là retention first-observed, không khẳng định cohort người dùng mới thật.

**AI có đúng không?** Nhóm đã duyệt cả mẫu 300 và phiếu 30. So nhãn chốt sau duyệt, v2 khớp 30/30 và baseline khớp 21/30. Vì nhãn chốt được chấp nhận sau khi xem AI nên đây là mức nhất quán sau rà soát, không phải accuracy trên tập độc lập. T00858 nhắc rằng reply có thể ngoài bài, T00975 có thể là hỏi sâu, T01544 là câu trùng gợi ý.

**Kiểm tay khớp bao nhiêu?** Nhóm xác nhận 9/10 cặp, cặp lệch P07–V03 liên quan đoạn xem lặp. Cần mã gốc để mở event và phân biệt tổng giây phát với độ phủ duy nhất. Kiểm hai thuật toán tự động khớp 10/10 mẫu seed 20 và 1.964 cặp toàn tập; chưa xác định đó có phải cùng mẫu kiểm tay của nhóm không.

**Bằng chứng AI có vấn đề?** T01763 hỏi ticket bị từ chối, T01764 hỏi lại thì được giải thích. T01884 hỏi ICC bị chuyển sang chọn đáp án. T01881–T01883 hỏi tiếp nguồn gốc phép tính nhưng phản hồi chủ yếu lặp công thức. Không suy ra tỷ lệ lỗi toàn sản phẩm từ những ca này.

**Pro user sâu thật hay chỉ nhắn nhiều?** Đã đọc 55 tin của bốn người. HV8B9262 nhiều reply nhưng 10/15 là đáp ngắn; HVC3A4A2 có giả thuyết riêng T01276 / T01277. Chủ động là số đếm, độ sâu cần nội dung.

**Nếu chỉ làm một thay đổi?** Sửa nhận diện hỏi định nghĩa và thêm bước tự giải thích ngắn sau học; đánh giá bằng kiểm tra hiểu độc lập, không thưởng số tin. Thử nghiệm phải có nhóm so sánh và cùng cửa sổ quan sát.

## Phần cần nhớ chính xác

- Không có lịch lớp: chưa xác nhận “trước buổi lớp”.
- Phát video không chứng minh chú ý; nhận xét nhiều lần không chứng minh đã sửa.
- Mẫu nhãn toàn lịch sử khác kỳ KPI 14 ngày.
- Nhãn chốt đã được nhóm duyệt và kiểm tay đã báo 9/10; còn thiếu ảnh trải nghiệm, lượt nhãn tay độc lập và mã nguồn cặp lệch.
