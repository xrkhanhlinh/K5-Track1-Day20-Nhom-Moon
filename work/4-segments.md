# Chặng 4 · Phân nhóm, pro user và trả lời sếp

## Định nghĩa nhóm bằng hành vi

Kỳ 17–30/11/2026, 314 người hoạt động sau lọc. Mỗi người đúng một nhóm, tổng bằng mẫu số. **Không dùng số video hoàn thành hay nhãn độ sâu để chia nhóm**, nên có thể dùng video làm đối chiếu ngoài định nghĩa.

- **Ghé qua:** 1–2 ngày có dấu vết.
- **Học chủ động:** ≥3 ngày và (≥5 tin ngoài mẫu có sẵn, **hoặc** ≥2 reply ngoài mẫu, **hoặc** ≥2 bản viết sổ và có reviewed trong kỳ).
- **Học đều:** ≥3 ngày nhưng chưa đạt điều kiện chủ động.

Tin ngoài mẫu có thể vẫn là chào / ngoài bài, nên đây là phân nhóm theo lượng hành động. “Học chủ động” không đồng nghĩa hiểu đúng hay học sâu. Luật nghi chép dựa trên trùng văn bản không xác nhận được nguồn gõ.

| Nhóm | Số người | % active | Có video ≥80% | Số cặp video đạt | Người chat ngoài mẫu / số tin | Reply | Người viết sổ / số ý |
|---|---|---|---|---|---|---|---|
| Ghé qua | 199 | 63,38% | 38/199 = 19,10% | 162 | 42 / 175 | 6 | 13 / 45 |
| Học đều | 97 | 30,89% | 56/97 = 57,73% | 529 | 21 / 37 | 1 | 4 / 4 |
| Học chủ động | 18 | 5,73% | 15/18 = 83,33% | 156 | 16 / 152 | 13 | 8 / 52 |

So sánh video: nhóm chủ động 15/18 = 83,33%, học đều 56/97 = 57,73%, ghé qua 38/199 = 19,10%. Không dùng chính số tin / số ngày để “phát hiện” nhóm chủ động có nhiều tin / nhiều ngày: đó là điều kiện chia nhóm. Khác biệt video vẫn có thể do mức động lực, trình độ hay thời gian học; chưa phải hiệu quả AI.

**Độ nhạy:** nếu chỉ bỏ mẫu nút có tiền tố, có 20 người chủ động. Bổ sung câu gợi ý trùng nguyên văn còn 18; vì vậy không bỏ qua luật nghi chép. Không điều chỉnh ngưỡng để tạo đủ pro user mong muốn.

## Chọn và kiểm 4 pro user

Chọn có chủ đích từ nhóm chủ động để bao phủ bốn kiểu: độ đều cao (HV365409), nhiều reply (HV8B9262), kết hợp sổ và hỏi làm rõ (HV66CBDC), và giả thuyết về dữ liệu kèm viết sổ (HVC3A4A2). Đây là mẫu định tính, không đại diện ngẫu nhiên cho cả 18 người.

Cả bốn thuộc `AI20K Level 3-4`; không nằm dev / coach / lớp chưa rõ. Đọc đầy đủ **55 tin toàn lịch sử và câu AI trả lời**, đối chiếu dấu vết video và sổ; gắn nhãn A mọi tin ở `pro-labels.csv`. Các số ngày / video / sổ trong bảng dưới thuộc kỳ 17–30/11; phân bố nhãn thuộc **toàn lịch sử của từng người**, tránh bỏ ngữ cảnh hình thành thói quen. Không suy đoán danh tính.

| Mã | Hành vi trong kỳ | Thời điểm / nhu cầu | Nhãn A toàn lịch sử | Độ sâu qua hội thoại | Đối chiếu video / sổ |
|---|---|---|---|---|---|
| HV365409 | 10 ngày; 42 video ≥80%; 9 tin ngoài mẫu; 0 reply; 0 ý sổ | Sáng sớm và buổi tối; có chuỗi hỏi kappa và phép tính chi phí | 16 tin: tu_hoi: 9; bam_nut: 1; hoi_sau: 6 | Hỏi sâu để hiểu từng phép tính, không chỉ xin đáp án; chưa thấy ý riêng theo bộ A | Không có sổ; nhiều lượt hidden nên phát video không chứng minh chú ý |
| HV66CBDC | 6 ngày; 31 video ≥80%; 10 tin ngoài mẫu; 1 reply; 3 ý sổ | Tập trung tối 20–24h; hỏi trace và eval harness | 14 tin: dap_ngan: 2; tu_hoi: 4; bam_nut: 4; hoi_sau: 3; coc_loc: 1 | Có hỏi tiếp để làm rõ; bốn câu trùng gợi ý và nhiều định nghĩa lặp lại nên chưa gọi kiến tạo mạnh | 3 ý sổ, mỗi ý nhờ nhận xét 1 lần; log không chứng minh đã sửa theo góp ý |
| HV8B9262 | 5 ngày; 2 video ≥80%; 13 tin ngoài mẫu; 8 reply; 0 ý sổ | Hay học tối 22h và sáng 10–11h; trao đổi về điều kiện GO | 15 tin: dap_ngan: 10; tu_hoi: 3; neu_y_rieng: 2 | Có hai ý kiến phân biệt điều kiện bắt buộc và việc còn tồn; đa số tin vẫn đáp ngắn | Không có bản viết sổ; chỉ 2 video đạt ngưỡng trong kỳ |
| HVC3A4A2 | 4 ngày; 2 video ≥80%; 2 tin ngoài mẫu; 0 reply; 3 ý sổ | Học sáng / đầu chiều; tranh luận nguồn dữ liệu và hiệu lực | 10 tin: neu_y_rieng: 2; hoi_sau: 2; bam_nut: 3; dap_ngan: 1; tu_hoi: 2 | Có giả thuyết riêng và hỏi sâu về hai file cùng hiệu lực | 3 ý sổ nền tảng; có diễn giải riêng nhưng vẫn thiếu ý theo phản hồi Snoop |

**Kiểm dấu vết video:** toàn lịch sử, HV365409 có 577 event video (133 lần flush do hidden); HV66CBDC 423 event (137 hidden); HV8B9262 98 event (50 hidden); HVC3A4A2 231 event (130 hidden). Hidden là lý do gửi đoạn phát, không phải bằng chứng chắc video phát khi người học vắng mặt. Chỉ từ số lần hidden không thể suy ra số giây mất tập trung.

**Kiểm sổ:** HV66CBDC và HVC3A4A2 đều có 3 bản viết, mỗi bản nhờ nhận xét 1 lần. Snoop nêu thiếu ý nhưng bản xuất chỉ có bản cuối, nên không chứng minh tiến bộ qua sửa. Hai hồ sơ còn lại không có bản viết; pro user không bắt buộc dùng mọi tính năng.

## Chấm 5 phản hồi AI cho mỗi hồ sơ

Mỗi người lấy 5 tin trải đều theo thứ tự thời gian ở vị trí `floor(i*(n−1)/4)`, i=0…4, để tránh chỉ chọn câu hay / dở. Chấm bởi AI hỗ trợ, không phải kiểm định chuyên gia. Rubric mỗi tiêu chí 0–2: (1) đúng nhu cầu hiện tại; (2) rõ ràng, tháo gỡ chỗ vướng; (3) có căn cứ trong ngữ cảnh / lập luận kiểm tra được. Căn cứ 1 nghĩa là có giải thích hoặc mốc bài nhưng chưa có bản bài gốc để xác minh toàn bộ; không diễn giải điểm này thành độ đúng khoa học.

| Người | Tin | Đúng nhu cầu | Rõ | Căn cứ | Tổng | Nhận xét |
|---|---|---|---|---|---|---|
| HV365409 | T00774 | 2 | 1 | 1 | 4/6 | Định nghĩa workflow ngắn nhưng chưa làm rõ điều phối bằng code |
| HV365409 | T01312 | 1 | 2 | 1 | 4/6 | Giải thích kappa nhưng chưa đưa cách tính theo yêu cầu |
| HV365409 | T01700 | 0 | 1 | 0 | 1/6 | Không đưa công thức được hỏi mà chuyển sang yêu cầu đọc ma trận |
| HV365409 | T01883 | 1 | 1 | 1 | 3/6 | Nêu công thức nhưng chưa giải thích nguồn gốc kỳ vọng |
| HV365409 | T02146 | 2 | 2 | 1 | 5/6 | Giải nghĩa MCP rõ; chưa xác minh được mốc bài gốc |
| HV8B9262 | T00959 | 1 | 2 | 1 | 4/6 | Hỏi gợi mở phù hợp nhưng chưa chốt định nghĩa |
| HV8B9262 | T01890 | 2 | 2 | 1 | 5/6 | Giải thích quy tắc khóa code theo ngữ cảnh bài |
| HV8B9262 | T01894 | 2 | 2 | 1 | 5/6 | Đáp đúng trọng tâm ngưỡng bắt buộc không bù bằng chi phí |
| HV8B9262 | T01900 | 1 | 1 | 1 | 3/6 | Lặp câu hỏi khiến vòng trao đổi kéo dài |
| HV8B9262 | T01904 | 2 | 2 | 1 | 5/6 | Chỉ ra phần còn thiếu là cách đo cụ thể |
| HV66CBDC | T01749 | 2 | 2 | 1 | 5/6 | Làm rõ giới hạn dữ liệu và nhu cầu tra cứu |
| HV66CBDC | T01753 | 2 | 2 | 1 | 5/6 | Nêu ranh giới gợi ý bằng model và kiểm bằng người |
| HV66CBDC | T01756 | 2 | 2 | 0 | 4/6 | Nêu các mốc số trace nhưng không đưa căn cứ kiểm chứng |
| HV66CBDC | T01759 | 2 | 2 | 1 | 5/6 | Mô tả được vòng chạy eval harness |
| HV66CBDC | T01764 | 2 | 2 | 1 | 5/6 | Giải thích ticket đúng trọng tâm; số tiền cần bài gốc để xác minh |
| HVC3A4A2 | T01276 | 1 | 2 | 1 | 4/6 | Phản hồi được giả thuyết nhưng tiếp tục hỏi thay vì giải thích |
| HVC3A4A2 | T01278 | 1 | 1 | 1 | 3/6 | Lặp lại chính câu hỏi của người học |
| HVC3A4A2 | T01280 | 1 | 2 | 2 | 5/6 | Nhận xét hash theo byte đúng logic nhưng vẫn hỏi tiếp |
| HVC3A4A2 | T01386 | 2 | 2 | 1 | 5/6 | Phân biệt tìm thiếu chứng cứ và xếp hạng lại rõ |
| HVC3A4A2 | T01733 | 2 | 2 | 1 | 5/6 | Định nghĩa vùng thiệt hại và gợi ý bằng chứng kiểm tra |

Trung bình /6: HV365409: 3.4, HV8B9262: 4.4, HV66CBDC: 4.8, HVC3A4A2: 4.4. Đây là mẫu mô tả 20 lượt, không phải tỷ lệ đúng trên toàn bộ sản phẩm. Ngoài mẫu hệ thống, các ca cần xem thêm là T01884 / T02145 của HV365409 và T01763 của HV66CBDC: hỏi thuật ngữ nhưng AI chuyển sang bài tập hoặc từ chối phạm vi. T01313–T01315 cần kiểm lại ví dụ và cách tính kappa; chưa dùng lời giải AI làm gold.

## So với số đông

Trong kỳ 17–30/11, **201/308 người có log video (65,26%) không có tin chat hay bản viết sổ trong cùng kỳ**. Điều này phù hợp nhận xét người dùng cung cấp sau khi xem xét hành vi: phần lớn chỉ xem. Tuy vậy, chỉ 39/201 người thuộc nhóm này có ít nhất một video đạt ngưỡng (19,40%). “Có xem”, “xem đủ”, “có hỏi / viết sổ” và “hiểu bài” là các mức khác nhau; không coi không hỏi AI là bằng chứng không hiểu. Đây là đối chiếu toàn tập, không gán các số này cho mẫu kiểm tay 10 cặp khi chưa xác nhận ID và kết quả mẫu.

Mẫu 300 có 8/300 tin ý riêng và 33/300 hỏi sâu. Trong bốn hồ sơ có cả hỏi để hiểu, đối thoại xây dựng lý do và nhiều lượt chỉ nhắc định nghĩa. HV8B9262 có 10/15 tin đáp ngắn dù nhiều reply; HV66CBDC có 4/14 câu trùng gợi ý. Điều này bác bỏ cách lấy số tin hoặc kiểu reply thay cho độ sâu. Các tỷ lệ cá nhân được đọc trên toàn bộ tin của người được chọn, không ngoại suy cho toàn bộ người học hoặc mọi pro user.

## Hai insight có dẫn chứng từ ít nhất hai người

1. **Cần tháo gỡ đúng vướng mắc trước khi yêu cầu học viên tiếp tục tự trả lời.** HV365409 hỏi nối T01881, T01882, T01883 để biết nguồn gốc phép tính, nhưng AI chủ yếu lặp công thức. HV66CBDC hỏi ticket tại T01763 bị giới hạn phạm vi, rồi T01764 nhận được giải nghĩa khi hỏi lại. Số lượt chat tăng ở đây có thể là ma sát; không tự coi là nhiều giá trị hơn. Các ca bổ sung T01884 / T02145 cho thấy cách chọn ý định có thể lẫn hỏi thuật ngữ với xin đáp án.
2. **Gợi hỏi cụ thể có thể tạo cơ hội nêu lập luận, nhưng số reply không bảo đảm điều đó.** HV8B9262 ở T01899 / T01901 phân biệt điều kiện bắt buộc với việc có người chịu trách nhiệm và hạn hoàn thành. HVC3A4A2 ở T01276 / T01277 nêu giả thuyết thiếu nguồn chuẩn và phản ví dụ hai bản cùng hiệu lực. Cả hai có nội dung tự xây dựng có thể kiểm bằng bộ A; không chỉ đồng ý với AI. Mẫu này gợi thiết kế prompt yêu cầu một lý do / phản ví dụ cụ thể thay vì kéo dài hỏi vặn chung chung.

**Đề xuất cho sản phẩm:** làm một pilot “học xong một ý → viết hai câu bằng lời mình → Snoop phản hồi có tiêu chí → kiểm tra hiểu lại”. Trước pilot, sửa nhầm ý định ở các câu hỏi định nghĩa để không ép người học làm quiz khi họ đang xin giải thích. So sánh theo phân bổ ngẫu nhiên ở mức người / lớp phù hợp, cùng nội dung và đủ thời gian theo dõi; metric chính là kiểm tra hiểu độc lập, guardrail là độ trễ và phản hồi sai nhu cầu. Chưa đưa mục tiêu tăng hay ROI khi chưa có baseline outcome và chi phí.

**Sự kiện tracking còn thiếu:** `understanding_check_submitted`, gắn `ma_hv`, `ngay_hoc`, mã câu hỏi / phiên bản, mã phản hồi AI liên quan, giai đoạn trước / sau trợ giúp, câu trả lời và kết quả chấm theo rubric được kiểm độc lập. Khi công bố dashboard chỉ đưa bảng tổng hợp; cần lịch lớp để xác định “trước buổi lớp”. Đây là cách đo kết quả, không lấy chính lời Snoop nói “đã đúng” làm bằng chứng duy nhất.

## Trả lời sếp

**Kết luận: Chưa đủ chứng cứ khẳng định Preclass làm người học hiểu bài trước buổi lớp; dữ liệu có tín hiệu đáng tiếp tục thử nghiệm AI theo mục tiêu cụ thể.**

| Con số | Định nghĩa | Mẫu số / kỳ |
|---|---|---|
| **109/314 = 34,71%** | Có ≥1 video phát ≥80% độ dài duy nhất | Người hoạt động sau lọc, 17–30/11 |
| **25/314 = 7,96%** | Có ≥1 bản viết Sổ hiểu bài không trống | Cùng tập active và cùng kỳ; chưa đánh giá hiểu đúng |
| **8 người / tuần, so với 5 tuần trước** | Cùng ngày học có video ≥80% và nhận xét sổ trong một tuần | Số người duy nhất; 24–30/11 so 17–23/11; số đếm nên không chia mẫu số |

**Một đề xuất:** tiếp tục một pilot AI nhỏ, sửa lỗi trả lời sai nhu cầu rồi đưa người học qua bước tự giải thích và kiểm tra hiểu; quyết định mở rộng theo kết quả học, không theo số tin nhắn.

**Một điều tracking còn thiếu:** kiểm tra hiểu trước / sau trợ giúp, có câu hỏi và rubric độc lập. Hiện chưa có đối chứng, lịch lớp hay chi phí phục vụ đầy đủ, nên chưa kết luận AI gây ra tiến bộ hoặc đáng mở rộng toàn bộ.
