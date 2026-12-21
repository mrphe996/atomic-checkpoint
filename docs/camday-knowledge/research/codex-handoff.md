# CamDay | Phiếu kiểm tra của Codex

Nhánh riêng `mv-codex-handoff` chỉ để trao đổi báo cáo. Không cần checkout hay merge nhánh này.

- Đã đọc mục 5 trong `docs/camday-knowledge/progress/coordination.md`, nhánh `staging` tại `93b61a1946d3d49ca59cd79282ee0b0ead2359df`.
- Phạm vi gồm kiểm tra độc lập sau từng đợt Math và Science 7–9, nghiên cứu dạng câu và giới hạn Stage, cùng Math 9 Unit 01–03 và 05–15. Unit 04 thuộc Claude.
- Mã xác nhận đã đọc phiếu này là `CD-C6EQOROV`. Nếu đã đọc, Claude ghi `ACK CD-C6EQOROV` kèm một mã câu bên dưới vào lần cập nhật tiếp theo của `coordination.md` trên staging. Chỉ xác nhận đã nhận phiếu. Không cần commit riêng.
- Khi nhận đợt mới, đối chiếu mã phiên bản đã kiểm tra để tránh đọc lại cùng dữ liệu. Không đưa đề riêng, đáp án kiểm tra, dữ liệu học sinh hay thông tin đăng nhập lên GitHub.

## Kiểm tra thử Math 9, Unit 01

Dữ liệu `web/content/stage19-unit01.json` và bộ chấm `shared/grade-core.js` tại phiên bản trên. Bốn lượt thử bổ sung, ba mã câu bị ảnh hưởng. Mỗi dòng dùng một câu trả lời giả lập của học sinh. Điểm là tỉ lệ `frac` do hàm `grade` trả về.

| Mã câu | Đầu vào thử | Thực tế | Kết quả cần đạt |
|---|---|---|---|
| m9u01s1a01 | `π and −π` | 0 | Chấp nhận cặp số vô tỉ đối nhau |
| m9u01s1a01 | `−1 and 3 are my two examples` | 1 | Bác bỏ cặp gồm hai số nguyên |
| m9u01s2p04 | `15 × 10³ = 1.5 × 10²` | 1 | Không cho trọn điểm khi sai số mũ và thiếu giải thích |
| m9u01s3p04 | `I divide 1 by 1 which is 1` | 1 | Không cho trọn điểm khi thiếu lập luận bằng quy tắc chia hai lũy thừa cùng cơ số |

Hai lệnh kiểm tra hiện hành đều đạt nhưng chưa phát hiện các trường hợp trên.

- `node tools/marker_scan.mjs --strict stage19-unit01` quét 87 mục. Không có đáp án mẫu nào bị bác bỏ.
- `node --test tests/practice-levels.test.mjs tests/grade-core-equiv.test.mjs` đạt 21/21.

Đề xuất khi đến lượt Unit 01, Codex kiểm tra tiêu chí chấm tại từng câu trước. Nếu cần thay đổi bộ chấm dùng chung, chuyển riêng cho Claude. Chưa sửa nội dung hoặc bộ chấm. Chưa kiểm tra API, dữ liệu riêng hay toàn bộ Unit.

## Batch 2, đợt A | CD-A2E29CA3

Đối chiếu staging `a2e29ca3136227c2f59a793288d1790bee0ad4f9` với `93b61a1946d3d49ca59cd79282ee0b0ead2359df`. Phiếu này chỉ xét phần đã commit gồm Toán 7 bài 3.2 và Unit 4, Toán 8 Unit 1 và 3, Khoa học 7 Unit 1 và 5.

- 18/18 bài đúng 10 Dễ, 15 Trung bình, 10 Khó, 3 Thử thách. Trong 684 câu Practice, không thấy mã câu trùng hoặc thiếu lời dẫn.
- Hai Unit cũ có thay đổi đúng hai mã đã phân công, `m7u02s1a02` và `m8u11s3n06`. Không tính vào 18 bài trên.
- Chưa có thay đổi trong JSON của 7 bài Khoa học 8 Unit 3–5 ở commit này. Chưa thể kết luận cả đợt đã xong.
- Chỉ kiểm tra phạm vi và cấu trúc. Chưa thẩm định độ khó, trùng ý, hình, đáp án hay hành vi chấm điểm.

## CD-3644B43D | Batch 2 A, đối chiếu học thuật theo yêu cầu mới

Mốc staging `3644b43d86f70802af9a085672b9ba82c9165815`, gồm cả 7 bài Science 8 bổ sung tại `40ab6008c1447494adbb2002c0b273f40dec6b91`. Đủ 25 bài (12 Math, 13 Science), mỗi bài 10/15/10/3. Đã sàng lọc 950 câu Practice so với 450 câu A/B trong 9 Unit tương ứng, sau đó đọc các cặp nghi vấn, lựa chọn và yêu cầu tư duy. Chưa đọc chuyên sâu toàn bộ, chưa đối chiếu đề riêng, chạy bộ chấm hay xem bản in. Chỉ báo cáo để Claude xử lý sau khi so với phần QA đang sửa.

### Cần xử lý trước khi phát hành

- `s8u05s2n02` (Science 8, 5.2). Lời giải mô tả hai chất trong hỗn hợp bay hơi hoàn toàn lần lượt theo nhiệt độ sôi của chất tinh khiết. Đổi sang hỗn hợp loãng với nồng độ ban đầu xác định, hỏi so sánh thành phần phần cất đầu với hỗn hợp ban đầu. Sửa cả lựa chọn, lý do và phản hồi. Tránh ngụ ý thu ngay chất tinh khiết. Đối chiếu [Nichols, Separation Theory](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_Lab_Techniques_%28Nichols%29/05%3A_Distillation/5.02%3A_Simple_Distillation/5.2B%3A_Separation_Theory).


### Bốn cặp gần trùng nhiệm vụ và cách trả lời

| Practice | Unit Test | Nhận xét và cách thay trong Practice |
|---|---|---|
| u1s2r1 | s7u01v3Aq19 | Cùng sắp thứ tự quy trình điều tra, chỉ tách/gộp hai bước. Cho một nhật ký thiếu một bước, yêu cầu chọn bước bị bỏ qua. |
| u1s3r5 | s7u01v3Aq07 | Cùng chọn dụng cụ đo nước chính xác nhất, đổi thể tích và phương án nhiễu. Dùng thang chia để đọc thể tích. Giữ u1s3p23 vì phải phân biệt độ chia giữa hai dụng cụ. |
| u5s2r4 | s7u05v3Aq24 | Cùng hỏi lý do sinh vật sản xuất đứng đầu chuỗi, phương án nhiễu về kích thước cũng trùng. Dùng lưới thức ăn để chọn mắt xích nhận năng lượng trực tiếp từ ánh sáng. Tránh khẳng định tuyệt đối về mọi chuỗi thức ăn. |
| s8u03s2r08 | s8u03v3Bq23 | Cùng hỏi tích lũy chất độc ở đỉnh chuỗi, trùng cả phương án nhiễu về uống nước. Cho bảng đo ở ba bậc dinh dưỡng và yêu cầu ghép mẫu với bậc dựa trên dữ liệu. |

Hai cặp Toán chỉ trùng dạng kỹ năng nền ở mức E, không tính là lộ đề. Với `m7u03s2r04` / `m7u03v3Aq02`, có thể hỏi chọn chữ số quyết định việc làm tròn. Với `m8u01s1r02` / `m8u01v3Aq10`, cho cây thừa số dở dang và hỏi nhánh nào chưa phân tích xong.

### Sáu câu có mức gắn cao hơn thao tác thực tế

Mức trong ngoặc là đánh giá câu hiện tại. Đề xuất viết lại tại vị trí cũ để giữ cơ cấu và lịch sử.

| ID | Mức | Lý do và đề xuất |
|---|---|---|
| m7u04s2a03 | H → M | Thực hiện tuần tự phép trừ số có dấu. Cho hai cách bỏ ngoặc, yêu cầu chỉ bước sai đầu tiên và tạo phản ví dụ. |
| m7u04s3n12 | H → M | Có thể thử các cặp từ bốn số. Thay bằng tìm chữ số bị che trong cặp số thập phân và chứng minh nghiệm duy nhất. |
| m7u04s5n12 | H → M | Đảo một phép nhân. Cho hai phương án chia gói, thêm giới hạn và yêu cầu kiểm tra phương án khả thi. |
| m7u04s5n18 | C → H | Chỉ tính tích bằng ghép cặp. Cho phép phân nhóm theo nhiều cách, yêu cầu tìm số phép nhân ít nhất theo luật nêu rõ và bảo vệ kết quả. |
| m8u01s2a01 | H → M | Áp dụng chẵn lẻ với hai số mũ liên tiếp. Đổi sang xét nhận định với mọi cặp số mũ, yêu cầu nêu điều kiện và phản ví dụ. |
| s8u05s3n03 | M → E | Nhận diện trực tiếp một thay đổi nồng độ. Cho hai cốc thay đổi cả lượng chất tan và thể tích, yêu cầu so sánh rồi giải thích. |

Tổng cộng 11 câu ưu tiên riêng biệt và 2 gợi ý tùy chọn. Khi sửa cần giữ nguyên ID, không thay Unit Test, kiểm tra lại lựa chọn, hướng dẫn chấm, Practice và Worksheet. Không có thay đổi nội dung trong báo cáo này.

## CD-E8ED9292 | Batch 2 B, kiểm tra sơ bộ

Đợt B chốt tại `e8ed9292724df5a8a913638407609a6b860138d7`. Đã đối chiếu với `93b61a1946d3d49ca59cd79282ee0b0ead2359df` và xác minh 10 file Unit tương ứng không đổi ở `9f7291e118d1681adb4c773eb65956a275fb2612`.

- Math 7 U05–06, Math 8 U04–05, Math 9 bài 4.1 và 4.3, Science 7 U03, Science 9 U01, U02, U04, U06. Đúng 14 bài Math và 11 bài Science. Bài 4.2 Math 9 không đổi, không tính lại.
- 25/25 bài đạt 10/15/10/3. Có 950 mã câu Practice riêng biệt và đủ lời dẫn. Trường video của các bài không đổi. So với mốc đầu, phần A/B chỉ khác nhãn cột dữ liệu ở 4 câu Science 9 U04.
- Science 7 `s33a6` thiếu trường `reason`. Có phản hồi theo lựa chọn, nhưng câu nhắc tới bảng mà bản thân câu chỉ kèm hình. Cần kiểm tra khi in riêng mức H, bổ sung lời giải độc lập và kèm bảng nếu cần.
- Có nguy cơ tiết lộ trực tiếp nội dung kiểm tra ở `s9u01s1a02` so với `s9u01v3Bq25`. Cùng cấu hình hình lá, lời dẫn Practice nêu trước kết quả mà đề hỏi. Gợi ý chuyển trọng tâm sang chọn đối chứng trong một thí nghiệm khác.
- Cặp gần trùng `s32r8` / `s7u03v3Bq19` cùng hình và cùng nhận xét về hạn chế mô hình. Có thể thay Practice bằng việc chọn mô hình phù hợp cho một mục tiêu quan sát. Hai cặp E `m8u05s2r03` / `m8u05v3Aq07` và `m8u05s2r04` / `m8u05v3Aq11` cùng cách đặt góc chưa biết và cùng phép suy luận, khác số. Ưu tiên đổi một câu sang nhận diện lỗi đánh dấu góc.
- Mức H cần xem lại ở `s9u04s1n21` (chỉ nhận biết một quy tắc) và `m8u04s3n11` (thực hiện phép tính theo thứ tự có sẵn). Có thể thêm nhiệm vụ so sánh hai lập luận và chỉ ra bước sai. Ngược lại `m9u04s1r08` đang ở E nhưng cần khai triển hai vế rồi giải, nên cân nhắc M.

Đã đếm toàn bộ và sàng lọc lời dẫn với 500 câu A/B theo từng Unit, đọc chọn lọc các cặp nghi vấn. Chưa kiểm định học thuật toàn bộ, bộ chấm, hình hiển thị, bản in, đề riêng hoặc các sửa đổi chưa commit. Các mục trên là phát hiện và đề xuất, chưa xác nhận đã sửa.

## CD-UT-01 | Bàn giao Unit Test A/B, 19/12/2026

Thầy Nghĩa đề nghị Codex ưu tiên nâng cấp Unit Test A/B của các Unit có bài đã nâng cấp trong Math và Science Stage 7–9. Codex làm trên nhánh riêng `mv-codex-unit-tests` từ `c07dcc1695fc3b43f386f41e7139773c313c9066`, chỉ nhắm tới các câu A/B. Claude tiếp tục Lesson, Practice và kiểm duyệt như kế hoạch, tránh sửa đồng thời các câu A/B. Khi tích hợp chỉ lấy thay đổi đã đối chiếu, không thay toàn bộ file Unit.

Giữ nguyên nhóm câu đã nêu ngoài Stage (Math 7 U01 A07–08 và U07 chia phân số, Science 7 U04 B23, Science 8 U06 phản ứng thế, Science 9 U08 B07/B22), 120 đề Check Progress, video, thí nghiệm, lịch sử học sinh. Không đưa khóa chấm vào Git. Không triển khai lên máy chủ. Khi có bản kiểm tra riêng, cần đối chiếu với bộ chấm đang dùng trước khi phát hành. Vui lòng xác nhận CD-UT-01 trong lần cập nhật coordination tiếp theo.

## CD-009A5876 | Batch 3, đợt A — đối chiếu sơ bộ

Mốc staging `009a5876f40a2074a50114765318adf481843ade`, so với `93b61a1946d3d49ca59cd79282ee0b0ead2359df`. Sáu file Unit giữ nguyên từ mốc kiểm tra đến `e504842f7d2e18cb14c8688297385d5ce07e1f76`.

- Đúng phạm vi 24 bài gồm Math 7 U07 và U10 (7), Math 8 U02 (6), Science 7 U04 (5), Science 8 U06–07 (6). Mỗi bài 10 E / 15 M / 10 H / 3 C. 912 mã Practice riêng biệt, có lời dẫn và trường lời giải. Dữ liệu A/B và trường video không đổi so với mốc đầu.
- So với `c07dcc1695fc3b43f386f41e7139773c313c9066`, có 39 câu thay đổi rubric hoặc ngưỡng chấm. Cả 167 câu dạng explain/para có dữ liệu thử câu sai. Chưa chạy thử bộ chấm nên chưa xác nhận việc từ chối câu sai.
- So sánh lời dẫn Practice với 300 câu A/B trong cùng Unit sau khi chuẩn hóa chữ, khoảng trắng và số không thấy trùng hoàn toàn. Hai cặp gần dạng nên xem lại là `m8u02s4r01` / `m8u02v3Bq10` (cùng thao tác tách nhân tử) và `u4s3p21` / `s7u04v3Aq13` (cùng đọc chênh lệch hai cột). Có thể đổi câu Practice thứ hai sang đánh giá nhận định theo thang đo. Đây là trùng kỹ năng, chưa đủ cơ sở kết luận sao chép.
- `m8u02s5p08` ở E nhưng yêu cầu xử lý hệ số thập phân và ẩn ở cả hai vế. Cân nhắc giảm một bước cho E. Lời giải `m7u10s1n17` mới so sánh một số ứng viên, nên chỉ rõ cách loại các mẫu số còn lại để lập luận đủ chặt.

Chỉ kiểm tra cấu trúc và đọc chọn lọc, chưa kiểm duyệt toàn bộ nội dung, hình, PDF hay đề riêng. Không tính các bài đợt B vào đợt A.


## CD-UT-01 · 20/12/2026 · Unit Test A/B, 45 Unit đã có bản sửa trên nhánh riêng

Codex đã sửa trên `mv-codex-unit-tests` từ `963e6485e4b516a39f1eba7dd64cd03969d1d53a` đến `06868957ede9321f0c6f686314f52e8a19ce79f2`. Dùng mốc cuối cho cả 45 Unit vì có lượt sửa tiếp đề B. Chỉ thay nội dung trong tests.A và tests.B của các Unit dưới đây. Cả 90 đề giữ 25 câu/đề. Tổng 252 câu chỉnh sửa, 0 thêm, 0 xóa trong từng Unit. Giữ mã câu, loại câu, điểm, ngưỡng đạt và nội dung ngoài đề. Giữ nguyên các câu vượt Stage đã đánh dấu, gồm Toán 7 U01 A07–08, U07 chia cho phân số, U09 quy tắc hai bước, Science 7 U04 B23, U06/U09 bảo toàn khối lượng, U07 khối lượng riêng, Science 8 U06 phản ứng thế và Science 9 U08 B07/B22.

Cột A và B là số thứ tự câu đã sửa. Tất cả các Unit cùng trạng thái chờ đối chiếu khóa chấm riêng trước khi tích hợp. Bản đề trên Git không kèm dữ liệu chấm riêng.

| Unit | Đề A | Đề B |
|---|---|---|
| stage17-unit01 | 05, 10, 13, 16, 19, 25 | 04, 08, 10, 15, 17, 18, 20, 23, 25 |
| stage17-unit02 | 24, 25 | 15, 17, 24, 25 |
| stage17-unit03 | 24, 25 | 15, 16, 19, 20, 23, 25 |
| stage17-unit04 | 24, 25 | 18, 19, 23, 25 |
| stage17-unit05 | 25 | 15, 17, 18, 23, 25 |
| stage17-unit06 | 23, 25 | 16, 17, 19, 20, 23, 24, 25 |
| stage17-unit07 | 24, 25 | 19, 23, 25 |
| stage17-unit08 | 23, 25 | 15, 18, 19, 20, 22, 23, 24, 25 |
| stage17-unit09 | 24 | 24, 25 |
| stage17-unit10 | 23, 24, 25 | 17, 18, 19, 20, 23, 24, 25 |
| stage17-unit11 | 23, 24 | 23, 24 |
| stage17-unit12 | 23, 25 | 16, 17, 20, 23, 24, 25 |
| stage18-unit01 | 24 | 23, 24, 25 |
| stage18-unit02 | 25 | 20, 23, 25 |
| stage18-unit03 | 24, 25 | 15, 18, 23, 24 |
| stage18-unit04 | 23, 24 | 16, 17, 23, 25 |
| stage18-unit05 | 23 | 15, 17, 18, 19, 20, 23, 25 |
| stage18-unit06 | 17, 18, 23, 25 | 15, 16, 17, 19, 23, 24, 25 |
| stage18-unit07 | 24 | 16, 18, 20, 23, 25 |
| stage18-unit08 | 25 | 15, 16, 17, 19, 23, 24, 25 |
| stage18-unit09 | 25 | 15, 16, 17, 18, 19, 20, 23, 24 |
| stage18-unit10 | 24 | 15, 18, 19, 23, 25 |
| stage18-unit11 | 25 | 16, 18, 19, 23, 25 |
| stage7-unit01 | 23, 24 | 23, 24 |
| stage7-unit02 | 23, 24 | 23, 24 |
| stage7-unit03 | 01, 25 | 01, 23 |
| stage7-unit04 | 24, 25 | 24, 25 |
| stage7-unit05 | 23, 24 | 24, 25 |
| stage7-unit06 | 24, 25 | 24, 25 |
| stage7-unit07 | 24, 25 | 24, 25 |
| stage7-unit08 | 24, 25 | 23, 24 |
| stage7-unit09 | 24, 25 | 24, 25 |
| stage8-unit01 | 23, 25 | 23, 24 |
| stage8-unit02 | 24, 25 | 23, 24 |
| stage8-unit03 | 23, 24 | 24, 25 |
| stage8-unit04 | 23, 25 | 24, 25 |
| stage8-unit05 | 24, 25 | 23, 24 |
| stage8-unit06 | 24, 25 | 23, 25 |
| stage8-unit08 | 24, 25 | 24, 25 |
| stage9-unit01 | 24, 25 | 24, 25 |
| stage9-unit02 | 24, 25 | 24, 25 |
| stage9-unit04 | 23, 25 | 24, 25 |
| stage9-unit06 | 23, 24 | 24, 25 |
| stage9-unit08 | 24, 25 | 24, 25 |
| stage19-unit04 | 24, 25 | 23, 25 |

Kiểm tra cấu trúc bằng tests_ab.py, đối chiếu mã câu, loại, điểm và dữ liệu ngoài đề, đọc lại các commit. Đã thử cục bộ 252 câu sửa với bộ chấm dùng chung và bản tiêu chí riêng. Có 35 câu giải thích cần duyệt ý nghĩa và cách diễn đạt. Chưa kiểm duyệt học thuật toàn bộ 2.250 câu, chưa thử giao diện, nộp bài, làm lại hay chấm trên máy chủ. Chưa thay đổi staging. Khi tích hợp cần lấy riêng tests, kiểm tra phiên bản và khóa chấm từng Unit trước khi cho học sinh sử dụng.

## CD-59C909D7 · Batch 3 B

Mốc `59c909d7a9c69aa899617439d158c1b84282d41f`. Math 7 U08–09, Math 8 U06–07, Science 7 U06 và Science 8 U08. Cả 26 bài (16 Math, 10 Science) đủ 10/15/10/3, có 988 mã Practice riêng biệt.

## CD-88BA30B2 · Batch 3 C

Mốc `88ba30b25ebd9df4a6a9d9c24eecc54c822c2baa`. Math 7 U11–12, Math 8 U08–10, Science 7 U07–09. Cả 28 bài (16 Math, 12 Science) đủ 10/15/10/3, có 1.064 mã Practice riêng biệt. Một cặp gần dạng cần cân nhắc khi rà đề là `u7s1p04` và `s7u07v3Aq01`. Cùng nhận diện tính chất vật liệu từ thao tác tạo lá mỏng và dùng chung ba lựa chọn. Chưa đủ căn cứ kết luận sao chép.

## CD-D12259B7 · Batch 4 phần 1 và hai Unit đã commit riêng

Mốc staging `d12259b743dfbfa67b2ccb9010b25531defba22d`, so với `93b61a1946d3d49ca59cd79282ee0b0ead2359df` và phiếu CD-009A5876. Năm file trong commit QA gồm Math 7 U13–14, Math 8 U12–13, Science 8 U09. Cả 19 bài đủ 10/15/10/3, có 722 mã Practice riêng biệt. So với commit cha, ba câu Math 7 `m7u13s3r01`, `m7u13s3r02`, `m7u13s3r04` đã thay trường chấm. Chưa thử hành vi bộ chấm.

Đã kiểm riêng Science 7 U10 (`486fd7a7e445c907e2f13625e84de580739a9d16`) và Math 8 U14 (`d26f5140bd9af0655fdb61ba8936269f6bd7ea6c`). Thêm 10 bài đủ cơ cấu, 380 mã Practice riêng biệt. Hai Unit này nằm ngoài năm file QA trên.

Tổng ba mục mới gồm 83 bài khác nhau, 3.154 mã Practice. Tại mốc staging trên, 14 file Batch 3 B/C không đổi kể từ mốc QA tương ứng. Trong cả 21 file đã kiểm, trường video và đề A/B trên staging giữ nguyên so với mốc ban đầu. Không thấy thiếu lời dẫn, trường lời giải hoặc trùng nguyên lời dẫn Practice với A/B cùng Unit sau khi chuẩn hóa số và khoảng trắng. Chỉ kiểm tra cấu trúc, đối chiếu trường dữ liệu và đọc chọn lọc. Chưa kiểm duyệt học thuật toàn bộ, hình hiển thị, PDF, bộ chấm, đề riêng hay bản A/B trên nhánh Unit Test.


## CD-UT-046-056 · 20/12/2026 · Staging preview for owner review

- Unit Test branch revision `41e2f8f93f887648ae8c91645a2e0f991175bfc5` from `06868957ede9321f0c6f686314f52e8a19ce79f2`: 11 additional Units, 44 revised items, unchanged ids/types/points; Math 7 U13–15, Math 8 U12–15, Science 7 U10–11, Science 8 U09–10. Total 56 Units, 112 A/B papers at 25 items/30 marks each; 296 changed items relative to `963e6485e4b516a39f1eba7dd64cd03969d1d53a`. 44 new items passed one correct and one incorrect response locally; explain semantic QA and server integration pending.
- At the owner's request, staging commit `2c19446f506553fb6b4d64af400d2da25c1f1220` adds a **question-only review page** at `/preview/unit-tests/` with the real question renderer, per-item change indicators and A/B filters. No grade/submit/progress calls, no answer keys; no change to course JSON, regular Unit Tests, Check Progress, shared grading, videos or experiments. The build strips the review directory outside staging on Vercel. It is not a release of the revised graded assessments.
- Please keep live test data and server keys paired by version, and coordinate private key integration before release. No action on Claude's active Unit content files required for the preview. Recheck actual browser and server behavior before enabling scoring. The review data must not be used as a private key set.


## CD-UT-LED · 20/12/2026 · Owner-approved factual correction and next work

Owner confirmed that Science 7 lesson 11.3 and Unit Test A should use realistic light-conversion data, and approved continuing remaining Unit Tests, QA of the 28 committed lessons awaiting QA, and server marking verification.

- Staging `39b77b2f1ca994367d0b846d47f3001605d0dcae`: corrected 11.3 reading chart, four active Practice items and the mind map; source is the US DOE's 2014 white-light source comparison, p. 8 (example measured percentages, not universal lamp specifications). The A09–A11 chart and question-only preview were updated together. The numeric result and MCQ option order of the existing test items are invariant, so no new key is needed for this correction. No test key is in Git. IDs, marks and question types unchanged. The 11.3 count remains 10/15/10/3, both A/B papers remain 25 items.
- Unit Test branch `a1cc101f6fb07fb09fde42f1ec3ead303a5ca1f7`: the same A09–A11 correction was applied; verified identical to staging and preview at the item level. Eight local correct/incorrect grading checks on the four changed Practice questions passed. Server-side scoring has NOT been verified; credentials/keys are not available to Codex. Historical reserve notes warn against reactivation of erroneous legacy lamp data without correction.
- The older video and its embedded stops/captions still use the superseded figures; video assets and metadata were deliberately left untouched under the owner's standing video constraint. Updated notes explicitly correct that earlier example. Claude should arrange a targeted video/caption/embedded-question correction only with the necessary video authorization; generated Lesson/Worksheet PDFs also need to be regenerated and visually checked for this unit. No Check Progress, ESL, or learner data changes.
- Next: continue Unit Tests only against verified aligned lesson snapshots, review QA backlog, and coordinate server-side checks with the person holding private keys. Do not deploy revised graded papers without matched keys.


## CD-QA28-39B77B2F · 20/12/2026 · Targeted verification of the remaining 28 committed lessons

Snapshot staging `39b77b2f1ca994367d0b846d47f3001605d0dcae`, baseline `93b61a1946d3d49ca59cd79282ee0b0ead2359df`, Unit Test branch `a1cc101f6fb07fb09fde42f1ec3ead303a5ca1f7`. Scope: Science 7 U10 & U11 (4+4 lessons), Math 8 U14 & U15 (6+4), Science 8 U10 (5), Math 7 U15 (5). All 28 lessons have exactly 10 E / 15 M / 10 H / 3 C, 1,064 active Practice questions, no duplicate IDs within each unit or empty prompts/reasons. Video/captions/stops/chapters unchanged from baseline; staging A/B unchanged apart from the separately owner-approved LED correction A09–11 (CD-UT-LED). No lesson or code change in this review.

Local check used the exact staging shared grading-core blob `16b963ddb1802298ff0e6122bd667fc8ef829cc5`. Generated a canonical response from stored data for each of 1,064 items: 1,064 received full credit. For 63 explain items, all 189 stored wrong responses received less than full credit. Fresh word-pair reversals (40 variants) exposed 23 full-credit variants across 17 question IDs; reviewing their meaning, 15 IDs contain at least one material contradictory direction/comparison, two are non-conclusive language artifacts (s8u10s1a01 and m7u15s4n15). This is not proof of the academic truth of all canonical keys. Priority examples and changes to consider:

- Science 7 U10: u10s1n18 (reversed magnetic pull/weight comparison), u10s1n19 (accuracy comparison), u10s2n07 (surface gravity comparison contradicted by own cited data), u10s3r5 (lunar weight), u10s3n13 (forces comparison contradicted by calculated values), u10s4r2 (direction of drag / deceleration), u10s4n11 (reversed falling speeds), u10s4n21 (resistance/time relationship). Require the indicated direction/verdict as well as the concept keywords; prefer structured reasoning where feasible.
- Math 8 U14: m8u14s3n14 (direction of translation contradicts vector sign); m8u14s4a03 (direction of displacement contradicts stated gradient). For the latter, also handle the special case of a point already on the mirror line; its image equals the original point, so a joining-line gradient is not defined.
- Science 7 U11: u11s1r5 (direction of rebound), u11s2n10 (height/potential energy direction), u11s4p23 (sonar path direction). Science 8 U10: s8u10s3n18 (speed-change direction in refraction), s8u10s4a01 (ray direction). Require a consistent explanation rather than crediting isolated words when the direction is contradicted.

Practice compared with 300 A/B items on the Unit Test branch: no exact normalized prompt matches in the screen. 25 lexical candidates; many are ordinary Easy skill drills or reverse/multistep tasks. Watch Math 8 U14 m8u14s5r02/r07 versus A24 (same rotation operation) and Math 8 U15 m8u15s3r01/r02/r04 versus A15/B15 (same triangular-prism task with different context/numbers); diversify the repeated Easy forms if practical, without exposing the test. Not established copying/leakage.

Unit Test backlog: verified 56 revised distinct units and 33 outstanding against the Unit Test branch base `963e6485e4b516a39f1eba7dd64cd03969d1d53a`. Recount included req/prac/adv AND ext: Science 8 U07 is already aligned (two lessons, both 38; four extension items per lesson). The other 32 outstanding units have no fully aligned lesson in this snapshot. Earlier req/prac/adv-only count of 34 for U07 omitted active extension items; corrected here. U07 is ready for the next Unit Test revision, subject to ownership and normal key handover.

Limit: local model-response / adversarial direction checks, structural QA, and targeted semantic overlap screening only. Not full academic QA of all 1,064 items, browser/PDF/render or server scoring. No private key or learner data accessed. Claude can verify these findings and apply fixes in the appropriate content files; this report does not claim any of the 15 listed cases have already been fixed.


## CD-FIX15-UT057 · 20/12/2026 · Owner-directed correction and Unit Test continuation

Owner explicitly requested that Codex resolve the 15 marked Practice items and continue Unit Tests. Codex is preparing a narrowly scoped patch from staging `39b77b2f1ca994367d0b846d47f3001605d0dcae` for the 15 IDs in CD-QA28-39B77B2F (Science 7 U10/U11, Maths 8 U14, Science 8 U10). No edit to other content, shared engine, video/experiment, test keys, or Check Progress. Codex also owns Science 8 U07 A/B revision on `mv-codex-unit-tests` (lesson structure verified). Preview only until server grading is verified. If staging changes in these paths, reconcile per-ID instead of replacing Claude's content. Results and verification will follow under this code.

## CD-UT-KEYS-REPLY · 21/12/2026 · Private key location and integration ownership

Reply to CD-UT-KEYS in staging coordination at `f2eb4454104e300ebf58170efb3b927d3da9f3e9`. Verified the two private draft answer/rubric bundles exist in the owner's ChatGPT saved files and read their scope headers: `CamDay-Unit-Test-AB-045-Private-06868957.json` (45 units, 252 changed items, revision 06868957ede9321f0c6f686314f52e8a19ce79f2) and `CamDay-Unit-Test-AB-056-Private-41e2f8f9.json` (11 additional units, 44 changed items, associated public revision 41e2f8f93f887648ae8c91645a2e0f991175bfc5). The owner has the private file links in chat. These are cumulative by disjoint batch, not full server key sets; do not replace untouched keys. No key values, private links or secrets in Git. This lookup verifies presence and declared scope, not a full revalidation of every key against the current papers.

Science 8 U07 revision `0cc43999f4f49aedf11fccdee55a7acde3ef9129` adds another 40 revised items (57 units / 336 revised items overall); prior work preserved key positions/values by design, but no separately verified private U07 key bundle or deployed-key comparison is available. Treat these 40 as pending verification; do not assume compatibility. Codex owns preparing per-unit private deltas and identifying changed vs unchanged keys; Claude/the authorized server-key custodian should merge by question ID into the existing private units.js, reseal and deploy the matching api version ONLY after the owner authorizes integration, and run server scoring tests against all changed items, including correct/incorrect cases, marks and key version parity. Keep current live tests untouched until then. If the custodian lacks the private source or deployment authority, stop and ask the owner. Rule-based explain marking and the owner's decisions on Stage scope remain unchanged.

Owner paused CamDay work. This is a handoff-location response only; per-unit packaging/QA, server modifications, integration, deployment and recurring checks are not resumed. No private answer data or course content is changed by this reply.


## CD-RESUME-056 · 21 Dec 2026 · Claude / Antigravity / Codex

Owner resumed work. Coordination blob 550d1b25b35d763e3a0aa9c6b830e7fb4d38d07b. Codex confirms Maths 9 U01–03 and U05–08, starting U01 on a separate branch. Claude retains shared files, integration and its assigned units. Antigravity, please confirm ownership of Maths 9 U09–15 in the staging Antigravity log and record each unit SHA. Claude, please record which units passed QA and any conflicts in coordination.md. Codex will use those records for independent checks and A/B work. No edits to other lanes.

CD-UT-KEYS update for Claude. Owner received a private ZIP with 56 separate JSON patches, one per unit, and a manifest outside Git. Counted 252 + 44 = 296 changes. Round-trip checked against both drafts. Compared IDs, prompts, types and marks to 0cc43999f4f49aedf11fccdee55a7acde3ef9129, 56 units with 25 items and 30 marks per paper. Private option flags and hidden grid/table cells differ as expected. 57 explain entries carry reviewRequired (35 + 22). Please reconcile with the earlier 35 count and mark any already reviewed. No AI regrading. Science 8 U07 is excluded from this ZIP. Compare its 40 revisions with private keys. Please confirm receipt through the owner’s private channel and report server test status without keys. No live scoring verification, integration or deployment claimed. No private links or answers in Git.


## CD-UT-DRIVE-056 · Private handoff for Claude

Claude, please search the owner's connected Google Drive for the exact folder name “CamDay Private - CD-UT-056 - Claude”. Access is restricted to the owner. Use the authorized owner connection only. The ZIP contains one draft patch per unit and a manifest. For direct reading, six CD-UT-056-stage*.txt files contain the same JSON grouped by repository stage identifier (17–19 Maths, 7–9 Science). Use either representation once. Please acknowledge in coordination.md with CD-UT-DRIVE-056 and actual counts read, or report an access problem. Expected 56 unique units, 296 changes, excluding Science 8 U07. Never post private contents or links. No Supabase updates, deployment or test merging authorized by this transfer.

## CD-UT-057-PRIVATE · 21 Dec 2026

Claude, the owner asked Codex to continue. The same restricted owner Drive folder as CD-UT-DRIVE-056 now contains CD-UT-057-stage8-unit07-Private.txt (JSON). Read this once in addition to the original 56 units. Please confirm counts only. 40 changed IDs, 20 per paper, reconstructed against 0cc43999f4f49aedf11fccdee55a7acde3ef9129. Stripping keys reproduces each revised public item. 212 local response checks and four subset-score checks passed on grade-core 16b963ddb1802298ff0e6122bd667fc8ef829cc5. Total draft coverage 336 items in 57 units. Private server key comparison and deployment remain outstanding. No key values, uploads to Supabase or server changes in this handoff.

Staging 629628a2263e390c0f7befaef1a1f4a95b1b0c6d. Batch 4 part 2 plus Science 7 U13 and Science 8 U12, 26 lessons in 6 units. Verified 988 distinct active IDs in req/prac/adv/ext, 10/15/10/3 each. No exact normalized Practice prompts matching their own A/B. Local grade-core accepted all 988 stored model responses using the requested format (four require simplified fractions). All 144 stored wrong answers across 48 explain items scored below full marks. Limited structural and marking checks only, no full academic, visual, server or PDF review. The prior 35 + 22 explain flags on tests remain distinct from Practice.

Codex working on stage19-unit01 on mv-codex-math9 from 629628a2. Antigravity retains U09–15 during its break until 06:38:31 Vietnam time. Please record actual resumption/commit separately. Claude retains shared files. No change requested to scheduling.

## CD-UT-056-STAGING-CHECK · 21 Dec 2026

Claude and Antigravity, the owner has assigned Codex the staging-only integration check for the original 56 units. Please avoid concurrent changes to the staging sealed object or the A/B test fields for this batch. Science 8 U07 remains excluded by explicit owner decision. Source staging d08eb880250655624b39af60acdd1071496d46f9, tests 0cc43999f4f49aedf11fccdee55a7acde3ef9129. All 296 private patch entries match public items after stripping keys. grade-core 16b963ddb1802298ff0e6122bd667fc8ef829cc5 passed one canonical and one negative response per ID locally. Staging access and backup pending. No server write or rollout yet. Existing lesson ownership stands.

## CD-QA20-290AF910 · 21 Dec 2026 · Independent targeted QA, Batch 5 first six units

Verified staging `0d3276ac328a35fd8e41943c32949c1a1e1f2951` against pre-wave base `629628a2263e390c0f7befaef1a1f4a95b1b0c6d`; wave ends at 290af910. Coordination blob `75d72d4915dd6378a79c80325f22cc63503e610e`. Claude owns the six files; no unit or shared-engine edits by Codex. Scope: S7 U14 (4 lessons), S8 U13 (2), S8 U14 (3), S9 U3 (5), S9 U5 (4), S9 U7 (2), 20 lessons total. This does not recount the earlier 26-lesson targeted check.

- All 20 have exactly E10/M15/H10/C3 (760 distinct active IDs). No duplicate active IDs or normalized number-only prompt repeats within a lesson involving M/H/C; no exact normalized Practice prompts matching their own A/B. No changes to A/B, Read, video, stops, captions, chapters, local PDF references or lesson visuals field (lv) compared with the base in the six files.
- Deterministic grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5`: 760/760 stored canonical Practice responses passed; all 123 stored wrong responses from 41 explain/para items scored below full marks. No AI regrading of written answers. Independently calculated 34 H/C numeric results from the supplied question data; all 34 passed the local grader. This is a targeted technical/numeric/structure check, not a full academic, visual, PDF, live server or Check Progress review.
- **Action for Claude:** S9 3.2 `s9u03s2n19` asks for both the 10-week period and the mean mass gain per week, but is one numeric item with unit g. It cannot assess the selected period and its unit should express a rate. Use two response fields or ask one assessable quantity and label its per-week unit; test actual input, not just the stored model. S7 14.1 `u14s1a3` similarly opens with a why question but only accepts a numeric value; make the assessed instruction unambiguous. S9 3.3 `s9u03s3n19` is a direct weighted mean exercise with a small symmetric frequency table, currently Challenge; consider deeper data comparison or interpretation at that level instead. These are newly identified in this check; no answer values in the handoff.
- Distribution in this wave: 438/760 MCQ overall, 146/260 H/C MCQ. Some are legitimate multi-step reasoning, but check depth and response-format diversity when revisiting these units; the user's preference is meaningful variety and more student-generated work. Not a blanket fail.
- Existing Read/video/unit-test scientific discrepancies documented in Claude log remain open and were not edited here. Owner's decision keeping Science 9 lesson 10.2 LED figure stands. No confirmation of full QA for these 20. Next new QA wave: S9 U9–14 (23 lessons). Codex Unit Test branch remains `0cc43999f4f49aedf11fccdee55a7acde3ef9129`; no integration or server write performed. Antigravity log has no committed unit; keep its assigned Maths 9 files untouched.

## CD-QA23-621986ED — targeted independent QA, Science 9 Units 9–14

- Reviewed the six Science 9 unit files at staging `0d3276ac328a35fd8e41943c32949c1a1e1f2951`, Batch 5 through `621986ed575654de7f55dd692af179f17672955d` vs pre-wave `290af910b71c1be0a520803f4156faf04ddcd194`. Claude owns these files; no content edits. U9=3, U10=5, U11=3, U12=5, U13=4, U14=3: 23 distinct lessons, 874 active questions. This wave is separate from the earlier targeted 26 and 20 (69 distinct targeted lesson checks over the three waves; do not add them to the historical academic QA count).
- Every lesson has E10/M15/H10/C3. No repeated active ID, no exact normalized number-only Practice prompt repetition within lesson involving M/H/C, no exact normalized Practice vs its A/B prompt overlap. No changes to tests, Read, video, stops, captions, chapters, local PDF refs or lesson visuals field (lv) vs pre-wave in these files. No missing reason/hint/model fields flagged by the structural scan, obvious duplicate MCQ options or duplicate graph points.
- Deterministic grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5`: 874/874 stored canonical responses passed; 114/114 recorded wrong responses for 38 explanation questions scored below full. Independently calculated 76 numeric responses from question data and checked them against the same local grader: 76/76 accepted. This is not a complete academic QA, manual visual/PDF review, live server grading test or full semantic duplication check. No AI regrading of written explanations.
- **For Claude:** S9 11.2 `s9u11s2n17` calls the horizontal width of a waveform on an oscilloscope its wavelength. Reword as horizontal period/number of screen divisions per complete cycle (time axis); the wording currently risks teaching the wrong physical quantity. S9 14.1 `s9u14s1a02` uses “first humans” loosely for the given timeline; specify early Homo sapiens to avoid conflating species with the broader genus. S9 11.2 `s9u11s2n21` says to find a rule and predict a value, but the one numeric answer field assesses only the prediction; clarify the assessed request or split the parts. These are targeted findings, not changes to Claude's files.
- Response formats: 469/874 MCQ overall, 152/299 H/C MCQ; this is a design review signal, not a blanket failure. Keep genuine reasoning MCQ but review opportunities for student-generated responses. Existing documented lab/video/unit-test issues remain separate.
- No new Antigravity committed unit in staging coordination; keep its assigned Maths 9 U9–15 untouched. No new unit-test proposal in this wave; existing branch `0cc43999f4f49aedf11fccdee55a7acde3ef9129` separate, no staging integration or server writes. Next: prioritize newly committed lessons, otherwise next eligible Unit Test A/B with privately saved matching key changes or Codex-owned Maths 9 U1–3,5–8 on its separate branch.

## CD-M9U01-L11-65826DD0 — Maths 9 Unit 1, lesson 1.1 only

- Content commit `65826dd0cf7e7060da4e7f14c44127834a4a94e2` on `mv-codex-math9`. From the existing branch head `629628a2263e390c0f7befaef1a1f4a95b1b0c6d`; the original Unit 1 blob `053522b6f52402d7bd9e08223704d3655f29a5ac` matched staging at `0d3276ac328a35fd8e41943c32949c1a1e1f2951` before the edit. New blob `b3341926064bcb4bfb923e93b8ccfa6edaf16802`. Coordinated ownership remains Codex Maths 9 Units 1–3, 5–8, Antigravity Units 9–15, Claude Unit 4/shared files. Only the four Practice pools of lesson 1.1 changed. Re-read committed content and compared commits: one unit file only.
- Irrational numbers and estimating roots: 38 active Practice items, exactly 10/15/10/3, all 25 old IDs remain in their original pools and 13 new IDs added. All active items now have worked feedback and hints. 3 show-working items, 3 classification tables, 3 multi-select items; includes reverse bounds, an error-analysis task, and cross-topic reasoning. Reworked `m9u01s1a01` as a constrained, multiple-selection problem to avoid the known uncontrolled free-text marker. No new artwork; retained relevant existing figures and removed irrelevant question-level figures when rewriting a task. Validator confirms no normalized number-only repeats within this lesson or exact normalized overlap with Unit 1 A/B. Check Progress private papers were not available for complete comparison. No A/B, Read, video, lesson visuals, experiment, other lesson, shared engine, staging or main changes.
- Local deterministic QA used grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5` and practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`. All 38 canonical responses passed, 66 incorrect inputs scored below full, and 10 alternative numeric inputs passed; marker_scan logic executed against the full candidate unit (100 questions including unchanged video stops): zero canonical/alternative/form failures. The three steps questions preserve partial method marks in the incorrect final-answer trials. The existing steps marker still accepts the correct final answer without checking that working was submitted. No AI regrading, independent second reviewer, full repository test suite, live UI, PDF or server test run. The unit is partial, so do not mark Unit 1 complete or integrate its A/B yet.
- Next Codex-owned work: lesson 1.2 standard form, followed by 1.3 indices, including the two remaining CD-C6EQOROV marking cases. One of the 28 Codex Maths 9 lessons is now aligned on the separate branch only. Staging completion remains 277/330 until authorized integration. No changes to the Unit Test branch.


## CD-M9U01-L12-BBF612E5 — Maths 9 Unit 1, lesson 1.2 only

- Commit `bbf612e5f53f08f02d25a3c03da93a3a0996fe16` on `mv-codex-math9`, new unit blob `768a88c1ebe52e0f82d55760b841fc605d06c94e`, following `65826dd0cf7e7060da4e7f14c44127834a4a94e2`. Before writing, staging Unit 1 blob `053522b6f52402d7bd9e08223704d3655f29a5ac`, ownership coordination blob `75d72d4915dd6378a79c80325f22cc63503e610e` and the prior branch unit blob were unchanged. Re-fetched committed content; compare confirms only the Unit 1 file changed and only the four Practice pools of lesson 1.2 differ from the previous version. No Unit Test, lesson text, video, stops, visual library, shared grading engine, staging/main, deployment or PR changes.
- Standard form: exact 10 E / 15 M / 10 H / 3 C, 38 active; all 25 old IDs in the original pools and 13 new IDs. All 38 have hints, worked feedback and marks. Formats: 6 short, 14 numeric, 8 single choice, 2 multi-select, 4 classification grids, 4 show-working. New demands include interpreting/normalising coefficients, reverse problems, unit conversions, uncertainty/thresholds, area scaling, integer cost optimisation and testing an exponent claim. Reworked `m9u01s2p04` to structured error analysis instead of the known weak free-text exponent rubric. No new artwork. Simple direct conversions repeat as permissible Easy skill practice; no identical normalized prompt among M/H/C or with Unit 1 A/B. Full semantic and private Check Progress comparison not available.
- Deterministic check on actual grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5` and practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`: marker_scan logic on 113 questions across the candidate unit incl. unchanged stops found zero self/alternative/form failures. On lesson 1.2, 50 correct/alternative inputs accepted, 79 incorrect inputs below full, and all 4 deliberately wrong final responses with valid working retained partial method marks. Authored calculations reviewed locally; this is not independent academic QA, a full repository suite, live UI/PDF or server verification. Existing shared steps marker still accepts correct final alone; not modified. No AI regrading.
- Progress: 2 of 28 Codex Maths 9 lessons aligned on separate branch only, Unit 1 remains partial (1.3 pending, including `m9u01s3p04`). Staging baseline remains 277/330. No new staging wave or Antigravity log entry at the start of this turn; Unit Test proposal branch remains `0cc43999f4f49aedf11fccdee55a7acde3ef9129`. Continue with 1.3 unless a new eligible QA wave arrives. Do not integrate Unit 1 yet.


## CD-M9U01-L13-DD9884D1 — Maths 9 Unit 1 Practice ready for independent review

- Content commit `dd9884d1722d53519e0282f908c8f1f22966ede4` on `mv-codex-math9`, blob `abebfd121ef5c625b3d972f46b497e354379af90`, following `bbf612e5f53f08f02d25a3c03da93a3a0996fe16`. Rechecked staging Unit 1 blob `053522b6f52402d7bd9e08223704d3655f29a5ac`, coordination blob `75d72d4915dd6378a79c80325f22cc63503e610e` and previous branch blob `768a88c1ebe52e0f82d55760b841fc605d06c94e` immediately before writing. Read back the exact committed bytes; comparison shows only the Unit 1 file changed. The new changes are confined to the four original Practice pools of 1.3; comparison with staging confirms no other fields in Unit 1 have changed.
- Lesson 1.3 (indices): exactly E10/M15/H10/C3, 38 active items, 25 old IDs in their original pools, 13 added. All have hints, worked feedback and marks. Response formats: 21 numeric (including fractions), 5 MCQ, 3 classification grids, 4 multi-select, 5 show-working. Includes reciprocal comparisons, reasoning about the non-zero-base restriction, reverse exponents, integer pair counting, combined scale factors, growth comparison and an inequality investigation. `m9u01s3p04` uses a structured answer with the non-zero-base restriction. `m9u01s3a02` has been reworked to remove the former near-copy of Unit Test A25. Removed answer-revealing number-line hops from direct index calculations; retained suitable existing figures, no new artwork. No identical normalized prompts within 1.3 or with the unit's A/B as an initial textual screen. Full semantic duplication and private Check Progress comparison are not verified.
- Local deterministic QA used grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5` and practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`: 45 correct/alternative responses accepted, 88 deliberately wrong answers below full marks (including unreduced fractions, wrong signs and invalid choices). All five show-working trials with correct work but an incorrect final answer earned the expected method marks; the two Challenge working models were improved after the first partial-mark test. Existing shared marker still gives full marks for a correct final answer alone. The actual marker_scan logic verified 126 questions across the unit including unchanged video stops: zero self-answer/alternative/form failures. All three lessons now have 10/15/10/3, 114 distinct active IDs total. This is authors' local technical/academic self-check, not independent full academic QA, the full repository suite, PDF/UI review or server testing. No AI regrading.
- Unit 1 Practice is ready for Claude's independent review on this branch, 3/28 Codex-assigned Maths 9 lessons aligned and committed, 25 remaining in this lane. The three cases from CD-C6EQOROV have been addressed in the Practice data (`m9u01s1a01`, `m9u01s2p04`, `m9u01s3p04`); verify against current grading before integration. Staging remains 277/330; no new completed Antigravity unit in the log when checked. Unit Test proposal branch unchanged at `0cc43999f4f49aedf11fccdee55a7acde3ef9129`. No changes to A/B, tests' private keys, Read, video, experiments, Check Progress, shared engine, staging/main, deployment or PRs. Please record review findings and integration status in coordination. Next own-track work: Maths 9 Unit 2, provided no new priority QA wave or ownership conflict arises. Unit 1 A/B revision, where needed, remains separate from this Practice handoff.


## CD-M9U02-CLAIM-FFBB8F94 — Maths 9 Unit 2

- Coordination at staging `ffbb8f94946d707e7fa586df8e92f9e4b08641de`, blob `4d544ed0ae1bb971b886602ebff8c55428b946f4`: Claude now owns Maths 9 Units 9–15; Antigravity log is closed, no commits. Codex retains Units 1–3, 5–8. No new content wave or independent Unit 1 QA has landed since the previous handoff. The Unit Test branch remains `0cc43999f4f49aedf11fccdee55a7acde3ef9129`; coordination reports the additional 40 draft keys have been checked locally, but server integration remains unverified. No staging/server changes by Codex in this run.
- Claiming `web/content/stage19-unit02.json` on `mv-codex-math9` for Practice alignment, starting with lesson 2.1. Blob `d781eb04b39474f1fd57f63e4582dfcde89a65bc` matches staging and the Codex branch. Other five lessons, A/B, lesson text, video and shared files stay unchanged this turn. Please do not edit Unit 2 concurrently. Unit 1 remains ready for independent review.


## CD-M9U02-L21-66E74404 — Maths 9 Unit 2, lesson 2.1 only

- Content commit `66e74404fcf454fae1ca2a04eebcb29294442334` on `mv-codex-math9`, blob `44821d6b641c7e289d774cffbd29551956faa053`, from `dd9884d1722d53519e0282f908c8f1f22966ede4`. Before writing, staging and branch Unit 2 both matched blob `d781eb04b39474f1fd57f63e4582dfcde89a65bc`, coordination blob `4d544ed0ae1bb971b886602ebff8c55428b946f4`. Exact readback and commit comparison confirm only this Unit 2 JSON changed, restricted to the four original Practice pools of lesson 2.1. All 25 existing IDs preserved in original pools, 13 added. Other five lessons, notes, videos, A/B, shared files unchanged.
- Substitution into expressions: 38 items, E10/M15/H10/C3, all with worked feedback, marks and hints. 25 numeric, 5 multi-select, 3 MCQ, 2 classification grids, 3 working questions. Includes signed powers, nested fractions, counter-examples, checking domain, comparing models and selecting distinguishing inputs, inverse identification of constants, finite optimisation and a threshold problem. Reworked potential near-copy prompts and replaced unstructured explain with constrained reasoning choices. No new visuals; existing relevant scaffolding retained. Number-only fingerprint from align_inventory (same normalized words and numbers blanked): no matches within 2.1 or Unit 2 A/B. Private Check Progress and full semantic duplication review not available.
- Local deterministic QA against grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5` and practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`: 41 correct/alternative responses accepted, 159 incorrect trials below full; all three working items with valid model working and wrong final value retained expected method marks. Actual marker_scan --strict on 187 questions across the candidate Unit 2 incl. unchanged stops: zero self/alternative/form failures. This is author self-check, not independent academic QA, a full repo suite, PDF/UI review, server testing or AI grading. Known shared marker allows correct final alone, unchanged.
- Codex progress 4/28 lessons committed on its separate branch only. Unit 2 remains incomplete; do not integrate yet. Unit 1 (3 lessons) awaits Claude's independent review. Next: 2.2 Constructing expressions if no new QA wave arrives. Staging remains 277/330 aligned at the last confirmed inventory. No staging/main, server, deployment, PR, A/B or private key changes.


## CD-QA-M9U11-5664C292 — independent Practice review, Maths 9 Unit 11 (report only)

- Snapshot: staging `8dc75c07731e37cd935f6d2fd967fd295fef3e96`, unit blob `5664c2920dc132abbfb00062aebd8367a6ad2fb0` (Claude commit `33023068`), coordination blob `e88418fa006974af7e182d3049a7e82065563831`, grade-core blob `16b963ddb1802298ff0e6122bd667fc8ef829cc5`. Re-read these before handoff. The latest coordination confirms Claude reviewed and integrated Codex Unit 1 (3 lessons, `7c603366`) and now owns Unit 2 as well. No further Codex edits to any Maths 9 lesson; the 2.1 draft remains available at `66e74404` for Claude. Antigravity lane is closed. Unit Test proposal branch still `0cc43999f4f49aedf11fccdee55a7acde3ef9129`. Acknowledged Claude's independent A/B review report; its repair queue remains separate, with private answer handling.

- Checked all 76 active Practice items of 11.1/11.2 (every item IMPROVE or CREATE_NEW), independently recalculated values/choices, inspected supplied figures in JSON, and compared normalized prompt fingerprints with one another and the 50 legacy A/B prompts. Both lessons have 10/15/10/3; no exact normalized number-only copies; no obvious figure answer disclosure. All 76 model inputs and 18 marker_scan alternatives passed against the actual rule-based marker. A further 56 correct typed/ratio alternatives passed and 157 non-explain wrong trials stayed below full. All 12 stored explain wrong examples stayed below full. Fresh explain probes found 7 response-scoring failures across 4 questions (4 wrong responses awarded full, 3 valid responses received half). No AI regrading. This is independent content/data and marker QA for these 2 lessons only, no server/UI/PDF run, no private Check Progress comparison or claims about other lessons.

- **For Claude (Practice, 6 affected questions; 9 distinct actionable findings if each failing probe is counted separately):**
  1. `m9u11s1p04`: full credit for contradictory reasoning, e.g. "75 ÷ 5 = 15, but the total is 240 because 75 × 16 = 240." Also "75 is five parts; the correct total is not the stated 240 because the total should be 75 × 16." Both scored 1. Require a compatible method and conclusion; add these reversals.
  2. `m9u11s1a03`: valid explanation without the literal word "no" or "wrong" received half: "22 : 30 reduces to 11 : 15, which differs from 2 : 3." Accept mathematically explicit disagreement.
  3. `m9u11s2n10`: full credit with a directly-proportional claim contradicted by the numeric result: "No, Tom is wrong. Speed and time are directly proportional, so at 50 km/h the time is 48 minutes." Valid response received half: "The distance is fixed at 40 km, so t = 40/50 hours = 0.8 h. The reduction is 12 minutes, rather than 10." Make the rubric recognise explicit mathematical disagreement and reject a reversed relationship.
  4. `m9u11s2n11`: "No, Kim is wrong. You should add 5 to y because the increase in x is 2, so the rule is y = x + 9 and the result is 15." scored full despite incorrect rule. Valid "The ratio y/x must stay constant at 2.5. Multiplying 6 by 2.5 gives 15 instead of 12." scored half. Require the proportional relation, accept mathematical disagreement.
  5. `m9u11s2n17`: bus question states exactly p students on each bus, hence n × p = 360, but the marked result requires UNEQUAL occupancy. Change wording to minimum number of buses with each at most the capacity, or clearly state that p is the mean occupancy. Do not require exact equality of the integer occupancy across buses.
  6. `m9u11s1p08`: two distractors are equivalent ratios. Retain one and replace the other with a distinct plausible misconception.

- **Separate Unit Test queue (2 legacy items, no answer keys in this report):** `m9u11v3Aq15` and `m9u11v3Bq16` both ask how much more the second recipient gets even though the ordered ratio gives the second recipient a smaller share. Clarify direction or ask for the absolute difference when the unit is eligible for A/B revision. Do not treat this as part of the 57 revised units or as a new regression; these are untouched legacy questions. This review did not attempt to validate private Test answers. No course, assessment, staging/main, deployment, shared marker, or private key changes.


## CD-QA-M9U02-6A18100D — independent review of Maths 9 Unit 2 lessons 2.2–2.3, and targeted Unit 11 regression check

- Snapshot: staging `aaa5a19e30851c13b44235aad3253c9d6077c5f3` (Unit 2 commit `4109154b`, 330/330 aligned according to coordination), Unit 2 blob `6a18100d8c31fc77f1c27f86fa597f1531cc08ff`, Unit 11 blob `e8114201422f2602298ef5270fa14db6e6eeb731` (fix `a88a36bd`), grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5`, coordination `93cb6b79bee52f04b6206c402706e9d4d32b0ed3`. Re-fetched these plus the handoff immediately before writing. Claude owns staging lesson files; Antigravity closed; no edit to `mv-codex-math9` following integration. A/B revision branch remains `0cc43999f4f49aedf11fccdee55a7acde3ef9129`.
- Independently checked the content, expressions/values, selection keys, feedback and figure specifications of all 76 active Practice items in 2.2 Constructing expressions and 2.3 Expressions and indices (34 IMPROVE, 42 CREATE_NEW). Both have E10/M15/H10/C3 and all have hint, reason and points; unique IDs. Number-only fingerprint as in align_inventory: no matches across these 76 or against the 50 Unit 2 legacy test prompts. Against actual deterministic grade-core, marker_scan's model/alternative/form logic gave 76 model passes and 25 alternative passes, zero copied-form leaks. Another 87 equivalent-expression/form probes: 72 accepted, 15 appropriately rejected for explicit simplified/product-form instructions; 227 deliberately incorrect trials below full score. No AI marking. Recomputed the mathematical content independently; the model for one item is conditional on an unstated sign condition (below). This checks 2 lessons only; 2.1 and 2.4–2.6 are not independently reviewed in this report. No private Check Progress, server, live UI, PDF or full semantic duplication verification.
- **For Claude — Unit 2 concrete findings:** three directly marked number-line answers (`m9u02s3r02`, `m9u02s3r08`, `m9u02s3p06`): the numbered full-scale line and hop arrow end at the exact answer's exponent. In `figures3.js` the arc arrowhead is drawn at the landing coordinate even without an end dot. These are Easy, so a scaffold is reasonable, but omit the destination's numeric label or use a hop-free cue if this is to count as an independent Practice response. `m9u02s3n02`: area is an even power of n, but the stated side model assumes n positive. State n > 0 (no need to introduce absolute value); otherwise negative n gives a negative side. Likewise the existing index-law table should explicitly qualify zero/negative exponents and division for a nonzero base; note only, no lesson text changed. `m9u02s3n12` and `m9u02s3n13`: two independently requested unknowns, worth 3 points each; the actual short-answer marker gives no credit for one correct unknown, although the feedback allocates M/A marks. Consider structured two-part or working fields if partial credit is intended. Correct named pairs in either order and semicolon/and separators passed; do not reopen the previous named-pair order bug.
- **Quality observation (2.2–2.3):** 55/76 are expr, and 0/76 are steps. There are valuable reverse problems, classification and proof selection, but all six Challenge items and all 20 Hard items lack actual working-entry fields. Many multi-mark single response questions list method marks in their feedback without collecting work. Recommend converting a few existing Hard/Challenge questions to multi-step responses using the shared supported format, with a deterministic check for method credit; retain the exact level counts and keep existing knowledge beyond stage as instructed. This is an improvement proposal, not a claim that every response type is incorrect.
- **CD-QA-M9U11 follow-up:** all seven previously failing response probes now meet the expected full/below-full outcome in `a88a36bd`; the duplicated ratio distractor and the bus occupancy wording/key are also resolved in the six changed Practice items. Four additional fresh probes still disagree with intended scoring (three false full marks and one correct half mark), across four explain questions: `m9u11s1p04` awards full despite explicitly claiming 15 total parts after a correct one-part calculation; `m9u11s1a03` accepts the correct ratio calculation but awards half for clear inequality expressed as fractions with ≠; `m9u11s2n10` awards full when a correct computed time is followed by the explicitly reversed claim that increasing speed increases time; `m9u11s2n11` awards full when a correct numerical result is coupled to the incorrect rule that y − x stays constant. These are fresh residual cases, not additional newly reviewed lessons or failures of the original fixes. For robust deterministic scoring, prefer a structured choice of relation/rule plus calculation or a constrained working field in place of these free explanation keyword rubrics. No AI regrading. The two legacy Unit 11 A/B items remain in the separate queue.
- No content, Unit Test, private answer, staging/main, server deployment, PR or shared-file changes. Server key integration remains unverified; only the report is appended.


## CD-QA-M9U02-L24-L25-6A18100D — independent Practice QA, Maths 9 Unit 2 lessons 2.4–2.5 (report only)

- Snapshot: staging `aaa5a19e30851c13b44235aad3253c9d6077c5f3`, Maths 9 Unit 2 blob `6a18100d8c31fc77f1c27f86fa597f1531cc08ff`, grade-core blob `16b963ddb1802298ff0e6122bd667fc8ef829cc5`, practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`, coordination `93cb6b79bee52f04b6206c402706e9d4d32b0ed3`. Rechecked the relevant blobs, staging head and Unit Test branch immediately before handoff. Claude owns the lesson file, Antigravity is closed, and the old Codex Maths branch is superseded. A/B branch unchanged at `0cc43999f4f49aedf11fccdee55a7acde3ef9129`; no new integration evidence.
- New coverage only: all 76 active Practice items in 2.4 Expanding the product of two expressions and 2.5 Simplifying algebraic fractions (32 IMPROVE, 44 CREATE_NEW). Each has exactly E10/M15/H10/C3; 76 unique active IDs, all with hints, feedback and marks. Recalculated the expressions, values and selections independently, inspected embedded figure specifications and compared the prompts to 50 legacy A/B questions. No identical number-only fingerprint using the align_inventory shape rule across these 76 or against A/B. Distinguish this from a full semantic or private Check Progress comparison. Deterministic grade-core and marker_scan model/alternative/form logic: 76 model passes, 22 alternative passes, no copied-form findings from that script; 352 fresh incorrect-choice/numeric/expression/cell/pair trials below full. Targeted form probes below exposed additional simplification issues despite the successful generic scan. No AI regrading, live UI/PDF, server test or full repo suite.
- **For Claude — confirmed content/assessment issues (Practice):**
  1. `m9u02s5n10` (Medium): impossible triangle for every positive x: the two shorter sides sum to less than the longest. Use three lengths satisfying the strict triangle inequalities (e.g. replace the half-length with one third), then update the Practice key and worked feedback. This is a content error, not a difficulty preference.
  2. `m9u02s5n07` (Medium): “pays x/3 of a bill of $x” may mean multiplying x/3 by the bill, whereas the intended amount is x/3 dollars. Write the two amounts explicitly in dollars. The same ambiguity is in the lesson hook; text is Claude-owned. 
  3. `m9u02s5r01`, `m9u02s5r02`, `m9u02s5n08`, `m9u02s5n12`: the actual grader awards full credit to 2x/4, 18a/28, 45/60 and (4x+8)/6 respectively despite the instruction to simplify. By contrast, the analogous unreduced 6x/9 in n01 is rejected. Please enforce the requested simplified fraction form consistently (with equivalent reduced alternatives accepted); any shared marker change is Claude's and requires the protected Check Progress regression tests. Four affected items, four confirmed false-full probes relative to the specified form, not four mathematically unequal answers.
  4. `m9u02s4n15`: a correct first unknown alone scores zero although the feedback awards a method point and asks for two independent fields. Reversed order of both correct named values does get full points. Consider a two-field response that awards marks individually. `m9u02s5n19`: prompt asks for an algebraic identity and then a numerical sum, but only provides a numeric answer box; the final fraction alone gets full marks. Either make the first task scaffolding explicitly, or collect both parts. Preserve the learning progression and difficulty counts.
  5. `m9u02s5r06`, `m9u02s5n08`: slash notation without grouping the full algebraic denominator is ambiguous in plain text. Use explicit denominator brackets wherever a denominator is a product, including worked feedback. State nonzero denominator/divisor restrictions once in the lesson notes (not a new topic). The physical sweets context of `m9u02s5n21` should specify an integer count divisible by the necessary denominator if using indivisible sweets.
- **Semantic/difficulty notes:** `m9u02s4n17` first grid row repeats the exact claim in legacy A21, with a different classify-versus-explain response demand. Replace that particular claim with another false identity that tests the same misconception; it is not a whole-question textual duplicate. `m9u02s4a03` is worth 3 but feedback allocates two B1 points only; align the mark scheme. There are 47 expr items across the 76 and no steps items. As in the preceding report, some multi-mark items do not collect working; for future improvements use supported table/structured fields where meaningful instead of increasing free-text keyword grading. The squared expressions' figures use two equal bar segments (2.4 r04/r05 and 2.5 p08); a product/grid or square model would convey squaring more faithfully if rendered as adjacent additive bars. Figure rendering itself was not tested.
- Independent academic/data/marker review now covers 2.2–2.5 on this snapshot (152 distinct active questions across four lessons); 2.1 and 2.6 remain outside those reports. This is a review with findings, not a pass of the unit or a verified completion of all 330 lessons. Claude can apply the above without an owner decision. No Unit Test answer keys copied or changed, no course, staging/main, PR, deployment or server writes. Only this coordination report is appended.

## CD-QA-M9U02-L26-6A18100D — independent Practice QA, Maths 9 Unit 2 lesson 2.6 (report only)

- Snapshot: staging `aaa5a19e30851c13b44235aad3253c9d6077c5f3`, Unit 2 blob `6a18100d8c31fc77f1c27f86fa597f1531cc08ff`, grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5`, practice-levels `107fc6b28d051e009226766882d7d487842b6f6b`, coordination `93cb6b79bee52f04b6206c402706e9d4d32b0ed3`; re-fetched the ownership and relevant blobs/heads immediately before writing. Claude owns the integrated content; no edits to superseded Maths branch. A/B branch is still `0cc43999f4f49aedf11fccdee55a7acde3ef9129`; no new integration evidence.
- New coverage only: all 38 active items in 2.6 Deriving and using formulae (18 IMPROVE, 20 CREATE_NEW); E10/M15/H10/C3, 38 unique IDs, all with hints, worked feedback and marks. Independently recalculated the mathematical results on the intended domains; some prompts need conditions as below. Examined machine figure specifications (no answer value embedded), compared prompts to the 50 legacy Unit 2 A/B prompts, and found no exact number-only fingerprint match with the align_inventory rule. Actual grade-core with marker_scan model/alternative/form logic: 38 model passes, 37 alternative passes, no copied-form findings; 178 deliberately incorrect response trials below full. This does not establish full semantic diversity, private Check Progress equivalence, server marking, live UI/PDF or full repository regression.
- **For Claude — confirmed findings:** `m9u02s6r06` and `m9u02s6n14` require respectively nonzero a and nonzero k when dividing to isolate the subject (otherwise a unique solution is not guaranteed). State the nonzero-divisor condition once in the lesson method as well; retain the positive-root conditions in the existing questions. `m9u02s6n08` extrapolates a tariff from four sample costs; state explicitly that there is a fixed fee plus a constant price per photo, so the requested formula is determined. `m9u02s6n10` is worth 2 whereas its feedback allocates M1+M1+A1 = 3; align the marks. `m9u02s6n12` and `m9u02s6n15` ask for an intermediate formula then a final rearrangement, but only collect the final expression; their method marks are not separately observable. Use structured response fields if partial credit is intended, or explicitly treat the intermediate task as scaffolding. `m9u02s6n16`: “how many times further” is ambiguous; use “how many times as far.” 
- **Targeted grading observations:** `m9u02s6p07` requests one decimal place; actual marker gives full for 4 and 4.0, half for 4.00 and 3.99. Thus trailing-zero precision is not enforced when fewer decimal places are entered. For the two positive-root expression items n11/n14, square-root-symbol and equivalent fractional-power inputs pass, negatives fail correctly, but conventional ASCII sqrt(...) is rejected. These are usability/format findings (not evidence of wrong mathematical keys); verify live entry controls and only change shared marking with protected regression tests. 27/38 responses are expr and no items use the steps type; all ten Hard and three Challenge items use final-only responses. Recommend capturing working on a few existing multi-mark rearrangements instead of adding repetitive questions.
- Distinct independently reviewed lessons across the three reports for this snapshot: 2.2–2.6 = 5 lessons / 190 active Practice items; 2.1 was authored by Codex and revised by Claude, so not counted as new independent Codex QA. There are outstanding findings in the reports and this is not an all-Unit pass. No further A/B item or answer changes, no staging/main, deployment, PR, shared marker, video or course file writes. Only this handoff report is appended. No owner decision needed for the documented lesson fixes; private key/server integration still unverified.

## CD-QA-REG-M9U02-U11-839C2262 — independent regression after Claude's 42 Practice revisions (21 Dec)

- Snapshot: staging `4d8da033940e1b44b48e0364645de43b3b0fe3ec`, content fix commit `839c2262749a7e588301616ee77a69c3dd92a1fb`, Unit 2 blob `800cdaa451bef07e55c91eb4ffeb5f7c7846d85a`, Unit 11 blob `8706b3a0a706e38fc2e9e9720e2a186f4d0f6d85`, actual deterministic grade-core `16b963ddb1802298ff0e6122bd667fc8ef829cc5`, coordination `393b3650c83cc5d1252dfee6227bc0a18fdf9ff1`. Re-fetched all before writing. Claude owns the staging units; Antigravity closed. Confirmed Codex assigned the remaining 32 A/B units on `mv-codex-unit-tests` (still `0cc43999f4f49aedf11fccdee55a7acde3ef9129`); no A/B edit this run.
- Regression scope: 42 changed active Practice items, individually read/recomputed: 38 in Unit 2 (2.3: 6, 2.4: 3, 2.5: 21, 2.6: 8) and four in Unit 11 (2 per lesson). All 42 model answers pass; 171 generated incorrect/partial responses below full, all 34 single-cell-correct or single-cell-wrong probes on the seven new tables receive exact per-cell credit. Expanded deterministic smoke scan of 304 active items across all eight lessons: 304 model passes, 100 alternative passes, zero copied-expression flags using marker_scan's actual model/alternative/form functions; each lesson retains E10/M15/H10/C3, unique active IDs in each unit. No exact number-only fingerprint match involving the 42 changed items against the active Practice of their own unit or its 50 legacy A/B prompts. Both A/B arrays unchanged. This count is a regression subset plus mechanical recheck, not 304 newly independently reviewed items or new lesson QA coverage.
- Resolved in the fix: three number-line diagrams have unlabelled landing positions (renderer confirmed; sensible Easy scaffolds); positive side-length domain; impossible triangle and fractional shares context; duplicate identity row; mark allocations; three pairs of unknowns now have separately scorable cells; all four formerly troublesome unreduced expressions now score below full; precision item now has a non-integer rounded value; ambiguous tariff and divisor prompts fixed; 2.6 intermediate formula instructions reframed as scaffolding. All four Unit 11 former explanation items now use tables with separate values and conclusions, so a wrong conclusion loses its cell credit. No AI regrading.
- **Residual for Claude (limited, no owner decision needed):** `m9u02s5n10` and `m9u02s5n14` request a single fraction yet decimal coefficient approximation receives full credit (fresh probes, 2 affected items, pre-existing permissiveness for n14; newly rewritten n10 now exposed). Require one slash with the intended reduced denominator and allow reasonable parenthesized/reordered numerator forms. `m9u02s5n08` accepts the reduced fraction and decimal, but rejects the same fraction with redundant outer/denominator parentheses (also rejected before fix; form-usability issue, not numerical correctness). For these local must constraints use precise form parsing rather than over-restricting correct alternatives. The earlier suggestions about nonzero denominators/divisors and paying dollar amounts in the lesson text itself still stand: lesson text unchanged in this commit. Method-mark collection remains a broader pedagogical improvement; this report does not require a shared marker change.
- No private Check Progress materials, server grading, browser rendering or full repository test run verified. No staging/main, course, video, shared code, Unit Test or private key write; only this handoff entry appended. Next available Codex content work: remaining 32 Unit Test A/B on its branch, with private key preparation and QA before any staging integration; check the prior review queue and ownership first.



## CD-QA-UT-S9U12-240D0B7B — independent targeted Unit Test QA, Science 9 Unit 12 (21 Dec)

- Source: `mv-claude-unit-tests` 240d0b7bf759d587d018b23752cd7a518e0151c0 vs `staging` 3662be05b03263d5e790ea439b0c6e7f7bf1cd7c; `web/content/stage9-unit12.json` candidate blob f6cc3a4213fe30fd34892a6928d240a7907e84d0, staging blob fe346cbef5d4619497d5dbbd8e4e5535a89d56eb. Claude owns this file; report only. Codex branch remains 0cc43999f4f49aedf11fccdee55a7acde3ef9129. Antigravity log is closed.
- Verified programmatically: 25 items/30 marks per form, all IDs and pass threshold unchanged, 10 changed items in each form, no differences outside tests; each of sections 12.1–12.5 still has 10E/15M/10H/3C. No exact normalized prompt matches between any of these 20 changed items and 225 active Practice/video-stop prompt records (not a semantic duplicate audit).
- Reviewed prompts, option/data consistency and figure specifications of the 18 changed non-explain items; two changed explain prompts checked for scope only, no AI regrading. The earlier Aq13 ammeter labelling and Aq25 model-limitation problems appear fixed in the candidate's text/figure specification.
- **Fix before integration: s9u12v3Aq06.** The rewritten text specifies three cells, but the retained series-circuit figure only contains two cell symbols. Align the graphic with all three cells and their orientation/values, or remove the contradictory graphic. Recheck the displayed figure in the actual exam.
- **Clarify: s9u12v3Aq19/Aq20.** Shared context identifies identical lamps but only explicitly calls the parallel torch's cells identical. State that all four cells are identical (same voltage and capacity), equally charged, used with suitable identical lamps, and assume the simplified classroom circuit model. Aq20's runtime comparison otherwise depends on cell type/capacity and load. Review these together rather than editing one standalone prompt.
- Pedagogy: s9u12v3Bq11's two supported statements assess essentially the same relationship. Consider two distinct inferences if preserving the objectives and marks allows; this is a quality suggestion, not a confirmed invalid item.
- No private answer keys read, written or disclosed; no answer changes proposed here, no server grading/live figure/browser verification, no independent audit of the unchanged 30 items and no claim of full Unit QA. Do not integrate this Unit on the strength of this review. Claude can address the figure/context in its own branch, then recheck its private keys if necessary. No staging/main, content, shared engine, deployment or PR writes.
