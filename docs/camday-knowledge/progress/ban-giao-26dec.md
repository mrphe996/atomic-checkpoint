# Bàn giao nhóm 2, đêm 25 rạng 26/12/2026 (nhánh `codex-fix-24dec`)

Mốc “trước” là `47999d29`. Làm theo lệnh 25/12 22:37 (tăng số người làm, ưu tiên lỗi còn mở của bản kiểm định gần nhất, kiểm độc lập song song). **Chưa nhập staging. Bản chính chỉ đổi hàm `media`, thầy Nghĩa đã đồng ý. Không thu giọng. Không đụng dữ liệu người học.** Tệp này công khai nên không ghi đáp án Unit Test.

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app
- Cách kiểm: **TĐ** = trình duyệt tự động, người học mô phỏng, phim giả đúng độ dài; **MÃ** = chạy thẳng trên mã và dữ liệu; **THẬT** = gọi trang và máy chủ thử đang chạy. Chưa có điện thoại thật, học sinh thật.

## 1. Phim

| Việc | Trước | Sau | Kiểm |
|---|---|---|---|
| 49 phim đã sửa | Chưa lên kho nào | Thầy Nghĩa tải lên kho riêng của dự án staging qua máy của mình (đồng ý 25/12 23:00). 49/49 tệp đúng chỗ. Cổng phim thử tìm trong kho này trước, không có mới hỏi cổng bản chính | THẬT: phim học thử mở, phim trả phí trả lời “cần đăng nhập”, tên lạ báo không có |
| 14 phim vẽ lại vài giây hình | Mảnh của khung khác nằm chồng lên hình, dòng điện chạy khi mạch hở, “now” nằm trong quá khứ | Vẽ lại đúng những giây đó, giữ lời, phụ đề, độ dài. Tên tăng một số (`…-4.mp4`) vì tệp trong kho không ghi đè | So từng khung: ngoài đoạn mã hoá lại, mọi khung và mọi gói tiếng giống hệt |
| Cổng thử khi tệp mới chưa tới | – | Phát bản ngay trước của chính phim đó, tự đổi khi tệp mới tới (chỉ ở hàm `media` của staging). 14 phim vẽ lại đã vào kho sáng 26/12 | THẬT |
| Clip X6 “Build an atom” | Chữ cuối 1,87 s | 2,87 s (thầy đồng ý) | MÃ |

Hai người xem lại 49 phim từng khung kèm nhận dạng lời nói: 13 lỗi phải sửa, 98 nên sửa, 126 nhỏ. Lỗi phải sửa và nên sửa đều đã đóng ngoài phim (dòng trên hình, một cái nhìn trước câu hỏi, câu hỏi), hoặc vẽ lại, hoặc nằm ở danh sách thu giọng. **Vẫn chưa ai nghe trọn 49 phim ở tốc độ thường, nên không ghi điểm trên 100.**

## 2. Các dòng còn chờ chứng minh của bản kiểm định: 46/46 đã xử lý

| Nhóm | Mã | Kết quả |
|---|---|---|
| Tiếng Anh | E22, E25, E28, E29, E79–E81, E87–E92, E100, E102 | Là lỗi. Dòng đúng trên hình đúng lúc lời nói sai; phần giải thích, luyện tập, thẻ từ sửa cùng. Tìm cùng loại: thêm khoảng 30 bài |
| Bài đọc tiếng Anh 6–9 | E93, E97, E98, E101 | 136 câu dừng hỏi về bài đọc nay hiện đoạn văn trước, giống từng chữ. Đã đọc cả 1 890 câu dừng của Stage 6–9 |
| Toán | M60, M65, M67, M71, M75–M78, M83, M85, M86 | Là lỗi, đã sửa; cùng loại ở 14 bài khác |
| Science | S00, S01, S06, S08, S16, S22, S27, S29, S36, S39, S44 | Là lỗi, đã sửa; cùng loại ở 19 bài khác |
| Science | S25, S31 | Không phải lỗi, có dẫn chứng theo giây |
| Science 7 8.3 | S15 | Đóng bằng nguồn: bài báo đăng 11/5/2017, Nature Communications 8:15126 |
| Thí nghiệm | X5 | Hành tinh đặt theo thứ tự nào cũng được, lời hướng dẫn nói đúng như vậy |
| Science | T05 | Đóng từ đợt trước |

## 3. Lỗi tìm thêm và đã sửa

| Lỗi | Ảnh hưởng | Sửa | Kiểm |
|---|---|---|---|
| **Bàn phím số của iPhone** | Ô nhập số mở bàn phím không có dấu trừ, dấu gạch phân số và dấu cách: 267 đáp án âm, khoảng 570 phân số và 159 hỗn số của Toán không gõ được; ô bảng trong Unit Test không gõ được chữ | Ba phím “−”, “/”, “space” cạnh mọi ô nhập số trên màn hình chạm (luôn đủ ba phím nên không gợi ý đáp án); ô bảng của đề mở bàn phím đầy đủ | `e2e_mobile`; TĐ. Cần thử trên iPhone thật |
| **Thí nghiệm không làm xong được** | Vật được chạm nhảy vào góc bàn ở 71/78 thí nghiệm; 62 chỗ đặt chỉ nhận kéo thả. Chạm trên điện thoại: tối đa 38/78 làm xong; chỉ bàn phím: 5/78; Science 4 Unit 2 và Science 5 Unit 5 không làm xong bằng cách nào. Chưa xong thí nghiệm thì chưa vào được Unit Test | Sửa ở bộ dùng chung và 27 thí nghiệm. Nay chạm, kéo, bàn phím, điện thoại nằm ngang: 78/78 | `e2e_exp`: máy chơi hết 78 thí nghiệm bằng đúng các bước “Show me”; TĐ. Chơi lại cả 78 trong WebKit (nhân của Safari): tìm thêm 4 thí nghiệm kẹt chỉ trên Safari, đã sửa, 78/78 |
| Công thức hiện sai | “53 ÷ 6 = 8 r 5” hiện thành “8r × 5”, “1 h 20” thành “1h × 20”, “(a) 8 × 5” thành “(a) × 8 × 5”: khoảng 400 chỗ; “2πr” hiện mã đỏ “\pir”: 193 chỗ ở Toán 8, 9 | Bộ xếp chữ công thức | `mathtype.test.mjs`: xếp thử mọi công thức của Toán; MÃ |
| Mất chỗ đang xem | Rời bài đúng lúc phim vừa tới thì lần sau phim chạy lại từ đầu | Chỗ đang xem được giữ | `e2e_film_load` 27/27; TĐ |
| **Phòng thi trên iPad** | Phòng thi mở toàn màn hình; iPad tự thoát khi vuốt xuống hoặc khi hiện cảnh báo gõ phím, mỗi lần tính là một lần rời phòng, lần thứ ba nộp bài | Trên iPad không mở toàn màn hình; đổi thẻ hay ứng dụng vẫn tính | `old-ipad.test.mjs`. Cần thử trên iPad thật |
| Đồng hồ phòng thi | Đề một trang dài: cuộn xuống là mất đồng hồ, trên mọi thiết bị; phần giải thích nguyên tố ở hàng dưới nằm ngoài tầm nhìn; phím toán trong đề rộng 18 px trên điện thoại | Thanh có đồng hồ luôn ở trên cùng; lời giải thích dính đầu bảng; bốn phím một hàng | `e2e_progress` 78/78 |
| Lời sau “Check answer” trên điện thoại | Nằm dưới thanh Back/Next | Trang tự cuộn đủ chỗ | `e2e_mobile` |
| Điểm bị giảm | Đúng ở Question Bank rồi sai ở Practice, ở lớp học hay phòng chạm Stage 1–2: mất tối đa 10 | Điểm đã nhận không bao giờ giảm. Bản ghi cũ giữ nguyên, không cộng không trừ | 200 000 bản ghi giả: 0 lần giảm; hai máy; MÃ, TĐ |
| Đáp án lộ dưới câu hỏi | Phụ đề vẽ trong phim đọc được dưới thẻ câu hỏi (888 phim) | Lớp che đậm hơn | `e2e_core_stops`; TĐ |
| “Keep watching” nằm dưới mép màn hình | Mọi phim, máy tính xách tay; trên điện thoại cả lời giải thích sau câu sai | Trang tự đưa phần vừa hiện vào tầm nhìn | `e2e_sci_video` 296, `e2e_core_stops`; TĐ |
| Toàn màn hình trên iPhone | Khung nằm lệch trong trang, nút thoát ngoài màn hình; bấm Back xong trang sau không cuộn được | Khung phủ đúng màn hình, trang sau cuộn được | Trình duyệt bỏ lệnh toàn màn hình như iPhone; TĐ. Đã thử trong WebKit; chưa thử iPhone thật |
| Bảng tuần hoàn trong phòng thi | Cột 1–6 không cuộn tới được trên điện thoại, iPad đứng | Bắt đầu từ cột 1 | `e2e_progress`; TĐ |
| Đăng nhập ở máy khác | Phòng luyện tập và phòng thi vẫn mở, làm tiếp không được lưu | Phòng tự đóng, trang đăng nhập nói lý do | `e2e_device` 10/10; TĐ |
| Câu đúng bị chấm sai | “20 °C”, “g per cm³”, “80 cm”, “about 8 hours”, “It is 45” trong phim… | Bộ chấm và danh sách câu trả lời của 357 câu gõ trong phim | Mục 4 |
| Gợi ý nói luôn đáp án | Sau lần sai thứ nhất, 51 gợi ý ở Science 7, 83 ở Science 8–9 và 18 ở Toán 5–9 nói ra đáp án nên lần thử thứ hai chỉ là chép lại | Gợi ý chỉ chỗ cần nhìn hoặc hỏi bước nhỏ hơn. Câu điền ô trống chỉ nhắc về ô đang sai | HINT-TELLS-01: bộ chấm tự đọc mọi gợi ý của 1 367 câu gõ |
| Kiến thức sai ở Science 8 14.3 | “Cánh buồm Mặt Trời được gió Mặt Trời đẩy” ở phim, bài đọc, luyện tập, sơ đồ, sách in. Thật ra là ánh sáng đẩy | Đã sửa mọi chỗ trên trang; trên phim có dòng đúng, câu nói chờ thu giọng | MÃ |
| Tên hai đường trên đồ thị đè lên nhau | 19 đồ thị đường ở Science 7–9, có đề Unit Test | Tên đường thấp nằm dưới đường | NAMES-OVER-01; vẽ lại cả 1 256 đồ thị để so |
| Bảng tên đảo ở giao diện tối | Chữ trắng trên nền trắng, không đọc được tên bài (Stage 1–6) | Bản đồ giữ màu sáng | Xem trên Chrome |
| Menu tài khoản, Stages, danh sách bài học trên iPhone | Chạm ra ngoài không đóng; danh sách che luôn nút của chính nó | Chạm ra ngoài là đóng; có nút Close | `e2e_ui` U30, U31 |
| Câu sai được chấm đúng | “not steel”, “steel and aluminium”, “30 km” cho câu hỏi vận tốc | Phủ định và nêu cả hai đáp án không được điểm | Mục 4 |
| Câu hỏi hỏi điều phim chưa nói, hoặc khác điều lời nói vừa hỏi | 10 và 17 bài Science 7–9 | Hỏi đúng điều vừa nói; câu đổi đáp án có mã riêng, bài đã xong vẫn là đã xong | `film-cards.test.mjs`; MÃ |
| Câu hỏi thiếu bảng, đồ thị, số liệu | 16 câu cần bảng hay đồ thị bị thẻ che; 199 câu Toán 3–9 chỉ có số liệu trong phim (“how many stickers?”); hai câu lấy đáp án khác với phim | Bảng, đồ thị, số liệu nằm ngay trên câu hỏi, kèm gợi ý và lời giải | HIDDEN-TABLE-01, HIDDEN-NUMBER-01, OTHER-ANSWER-01; MÃ |
| Lời sau câu sai không khớp | “What is its main job?”, “does this cell need it?” ở hơn 1 200 câu không liên quan | Lời chung đúng nghĩa | `learner-marking.test.mjs`; MÃ |
| Lời giới thiệu không đúng | Trang giới thiệu hứa mỗi câu sai có “a similar question”: chỉ đúng với 31 câu | Nói đúng cách làm việc: gợi ý, lần thử thứ hai, rồi lời giải từng bước (năm ngôn ngữ) | Đọc |
| Sách in cũ, sai chữ | Lệnh in cũ đưa ghi chú cũ đè lên 181 bài Toán đã sửa; 50 đồ thị ở 31 tập không được vẽ; khoảng 1 150 đáp án in hai lần, phân số in thành 0.7142857…; 66 hình Science mất nhãn | Sách lấy đúng bài học hiện tại, dừng lại khi một hình không vẽ được. In lại đủ 219 tập | `check_books.py`; xem mắt vài trăm trang |
| Hình cạnh bài đọc bị cắt mép | 15 hình của Science 3–9 mất phần quan trọng (Science 3 5.1 không thấy mũi tên “pull”); tranh kéo co cạnh câu “kéo bằng nhau” có hai mũi tên lệch; tên dài cạnh biểu đồ tròn bị cắt | Hiện đủ hình, hai mũi tên bằng nhau, biểu đồ rộng theo tên | BOOK-EDGES-01; xem mắt |
| Tập ghi chú in tiếng Anh 6–9 | 134 câu hỏi về bài đọc mà tập in không có đoạn văn; vài quy tắc cũ | Đoạn văn đứng trên câu hỏi, câu chữ đúng. In lại cùng đợt phát hành | `check_books.py`; MÃ |

## 4. Bộ chấm

Bộ chấm bỏ những từ không nói gì thêm (“It is …”, “The answer is …”, “x = …”, dấu chấm cuối) rồi mới chấm; câu phủ định hoặc nêu cả đáp án đúng lẫn đáp án sai thì không được điểm. “does not change”, “no vegetables” (khi câu hỏi hỏi thiếu gì), “not only oxygen” vẫn đúng.

| Dạng trả lời | Trước | Sau | Số lần thử |
|---|---|---|---|
| “It is A”, “A.”, “x = 45” | sai | đúng | 35 996 trong 58 496 lần |
| “not A”, “It isn't A” | đúng | sai | 735 trong 19 674 lần |
| Nêu A cùng một đáp án sai đã biết | đúng | sai | 105 trong 1 990 lần |
| Đáp án sai khác | sai | sai | 0 thay đổi trong 171 429 lần |
| Số trong một câu (“It is 45”) | “Please enter a number.” | đọc được số | cả 9 658 câu |

240 đề Progress Check, 90 đề tiếng Anh và 7 647 câu gõ tiếng Anh: điểm không đổi.

**Unit Test của Toán và Science (có đáp án riêng tư)** so ngay trên máy chủ thử của staging; máy chủ chỉ trả về số đếm và mã câu, không trả đáp án (hàm tạm đã đóng lại ngay sau khi chạy). 226 Unit, 401 câu gõ và 3 469 câu số: không câu trả lời đúng nào bị mất điểm, không câu trả lời sai nào được thêm điểm. Số nằm trong câu (“It is 45”) đọc được thêm 7 564 trong 10 407 lần; “not A” hết được điểm (15 lần).

Phần chấm mới còn đọc được câu trả lời viết thành câu ngắn (“It forms rust”, “twenty thousand”, “4 times greater”), trong phim, Practice và Unit Test như nhau. Thử trên đề Unit Test với đáp án thật (332 trong 401 câu gõ; 69 câu còn lại chỉ qua lượt so đơn giản hơn ở trên): câu đúng viết thành câu được nhận 50 → 6 952 trong 6 990 lần; 64 747 câu trả lời sai: không câu nào được nhận thêm. 6 570 câu dạng khác (chọn, nối, bảng, bài giải) không đi qua phần chấm vừa đổi.

## 5. Người kiểm độc lập

Không tham gia sửa. Lượt này tìm 2 lỗi nặng (nút “Keep watching”, toàn màn hình iPhone), 6 lỗi vừa, còn lại nhỏ. Tất cả đã sửa, trừ các việc ở mục 6. Hai dòng trên hình bị mất khi ghép ba nhánh cũng do người kiểm phát hiện; nay `film_cards.py` dừng lại nếu một dòng sắp bị bỏ.

| Người kiểm | Phạm vi | Tìm thấy | Kết quả |
|---|---|---|---|
| 1. Dòng còn chờ | 46 dòng của bản kiểm định, trong Chrome, máy tính và điện thoại | 2 nặng, 6 vừa, còn lại nhỏ | 45 dòng sửa: nhận cả 45; S15 đóng bằng nguồn |
| 2. Safari | 78 thí nghiệm, bốn phim, mọi dạng câu hỏi, ba đề thi trong WebKit (nhân của Safari), khổ iPhone | 1 nặng (4 thí nghiệm kẹt), 2 vừa (vật đang cầm không sáng, toàn màn hình của iPhone cũ), vài lỗi nhỏ | Đã sửa, đã chơi lại |
| 3. Đọc Toán | 269 câu dừng vừa đổi | 6 phải sửa, 75 nên sửa | Đã sửa hết |
| 4. Đọc Science 7 và các stage nhỏ | 127 câu vừa đổi | 14 phải sửa, 76 nên sửa | Đã sửa (13/14 phải sửa trong câu hỏi, mục còn lại trong bộ chấm). Tìm thêm: 51 gợi ý nói luôn đáp án |
| 5. Đọc Science 8, 9 | 223 câu vừa đổi | 10 phải sửa và một nhóm câu đúng bị từ chối, 30 nên sửa | Đã sửa hết. Câu trả lời đúng do người đọc nghĩ ra mà bị từ chối: 569 → 100 trong 1 913; câu sai được nhận: 23 → 5 trong 1 941 |

## 6. Chưa đóng

| Việc | Vì sao | Cần gì |
|---|---|---|
| 51 phim có giọng mới (mục 9) chưa vào kho thử | Đã tải lên và lên bản chính (26/12) | – |
| Bốn phim của mục 9 đổi hình quá 30 s hoặc 15% | Một dòng chữ sửa đứng lâu trên hình | Thầy Nghĩa duyệt riêng |
| Sáu phim Science vượt 30 s hoặc 15% | Vượt mức cho phép | Thầy Nghĩa |
| T02, câu về máu ở Science 8 2.3 | Lệnh yêu cầu giáo viên duyệt | Giáo viên môn |
| Sách in và tập ghi chú | Đã in lại đủ 219 tập sách (4 500 trang, 862 MB) và 117 tập ghi chú Toán từ bài học hiện tại, để ở thư mục riêng trên máy làm việc | Đưa lên kho tài liệu cùng đợt phát hành (`release.py`, từ chối nếu bài học đã đổi) |
| Khoảng 1 380 câu dừng (Science 1–6, Toán) chỉ có lời nhắc chung sau hai lần sai | Tìm thấy trong đợt này, chưa làm | Đợt sau |
| 10 phim khác có “now” sai chỗ, 3 phim mạch điện | Đã có dòng trên hình; cần vẽ lại | Đợt vẽ sau |
| Điện thoại thật, iPhone thật, trình đọc màn hình, học sinh thật | Chỉ có mô phỏng | Người thử |

## 7. Quay lại

Trang: đưa nhánh về `47999d29`. Phim: gỡ biến `VIDEO_GATE` của nhánh trên Vercel, trang hỏi lại cổng bản chính. Máy chủ chấm thử: ghim `api-trial` về `5da4c432`. Bản ghi người học không cần chuyển đổi.

## 8. Chạy lại

```
npm run test:all                       # mọi phép thử, một dòng cho mỗi phép
python3 tests/e2e_exp.py               # 78 thí nghiệm bằng chạm, bàn phím, nằm ngang (T=2400)
python3 content/authoring/film_cards.py --check; python3 content/authoring/film_rev.py
```

Kết quả trên bản cuối của nhánh (đêm 26/12):

| Phép thử | Kết quả |
|---|---|
| `tests/*.test.mjs` (không có `api`, cần đáp án riêng tư) | 175/175 |
| `check_books.py` trên bản in mới | 586 bài, 493 hình: 0 lỗi |
| `check_sci_video`, `check_maths_video`, `stop_answers`, `marker_scan`, `film_cards --check` | 147 bài, 66 bài, 1 638 câu trả lời: 0 lỗi |
| `e2e_exp` (chạm, nằm ngang, bàn phím) | 78/78, 13/13, 78/78 |
| `e2e` · `e2e_ui` · `e2e_mobile` · `e2e_progress` | 74/74 · 34/34 · 142/142 · 78/78 |
| `e2e_film_cards` · `e2e_sci_video` · `e2e_core_stops` · `e2e_rewatch` · `e2e_film_load` | 627/627 · 296/296 · 26/26 · 15/15 · 27/27 |
| `e2e_eou` · `e2e_maths_book` · `e2e_maths` · `e2e_study` · `e2e_homework` · `e2e_device` · `e2e_profile` | 955/955 · 98/98 · 20/20 · 11/11 · 9/9 · 10/10 · 13/13 |
| Máy chủ thử `api-trial` | 762 đề, 0 đề thiếu; chạy đúng bộ chấm của trang |
| Tệp trên trang thử | app, bộ chấm, thí nghiệm, kiểu chữ và bốn tệp bài học: giống hệt nhánh |

Chưa chạy: `api.test.mjs` và mọi thứ cần điện thoại thật, tiếng thật, học sinh thật.

## 9. Thu lại giọng, trưa 26/12

Thầy Nghĩa duyệt danh sách 75 câu lúc 10:06 (giờ Tokyo). Mọi câu thu đúng chữ trong danh sách, bằng đúng giọng của từng phim, đặt vào chỗ câu cũ. Phụ đề và chữ trên hình đổi theo. Độ dài phim không đổi. **Chưa ai nghe bằng tai: chỉ có máy nhận dạng lời nói, đo âm lượng, đo khoảng nghỉ và xem hình.**

| Việc | Kết quả |
|---|---|
| Phim | 51 phim, 75 câu ở 79 chỗ: ESL 27, Science 20, Toán 4 |
| Ký tự đã dùng | 4 189 trong 4 205 được duyệt (75 câu và ba câu ngắn thu lại, trong đó một câu do lấy nhầm chữ của bản nháp) |
| Phần hình đổi | 641 s trong 15 292 s (4,2%). Mọi hình khác được chép nguyên |
| Lần kiểm 1 | Hai người kiểm độc lập, đủ 51 phim: 27 phim không lỗi. Lỗi nặng nhất: bảy phim mất một chữ của câu bên cạnh (chữ “B.” của đáp án, “Stop”, “Use”), một phim vẽ bằng bộ dựng của ngày khác |
| Lần kiểm 2 | 19 phim làm lại, người kiểm thứ ba: 13 không lỗi, 5 phim làm lại lần nữa (hai chữ dính âm đầu của câu cũ, một chữ “A” quá ngắn, hai phụ đề). Phim còn lại đo được 0,24 s nghỉ, để nguyên |
| Dòng trên hình | 73 dòng vá tạm tự gỡ hoặc được gỡ vì phim đã nói đúng; 2 dòng mới |
| Phép thử | Phim nào có “bộ dựng của ngày khác” thì công cụ dừng (OLD-PAGE-01) |

Vượt mốc 30 s hoặc 15%, cần duyệt riêng:

| Phim | Hình đổi | Vì sao |
|---|---|---|
| ESL 7 4.6 | 50,6 s (11,8%) | Ví dụ “wood becomes harder” đứng ở bốn cảnh |
| ESL 6 6.1 | 42,4 s (9,1%) | Bốn câu quy tắc, mỗi câu một dòng đứng hết cảnh |
| Science 8 13.2 | 33,8 s (11,5%) | Thẻ “4.5 và 12 °C” đứng suốt cảnh đầu |
| Science 9 5.1 | 16,8 s (17,1%) | Phim chỉ dài 98 s; thẻ và câu hỏi về kim cương, than |

Để nguyên, có lý do: ESL 3 4.4 đọc câu mới nhanh hơn câu bên cạnh (chỗ hẹp); Science 7 14.2 thẻ ghi “24 h 50 min”, lời nói “a day”; Science 8 2.3 cột máu vẽ 41/56 trong khi số ghi 55/44 (hình cũ, chờ giáo viên môn). ESL 4 1.2 còn một chỗ (giây 71) phim nói “After enjoy, love and like, use -ing”: trên hình có dòng “She loves to swim” cũng đúng.

**Hình cạnh bài đọc (Science 3–6).** 17 hình lấy từ phim bị thiếu vật chuyển động: hộp “gas” trống, cốc và bát không có nước cam, bạn nhỏ không có quả bóng, “reactants” không có gì, “ice floats” không có đá, người hắt hơi không có giọt bắn, “Reading in bed” không có đèn. Đã vẽ thêm vào đúng 17 hình; đã xem 981 hình cùng loại, 116 hình có đường chuyển động, không còn hình nào sai nghĩa. Chín tập sách in có các hình này đã in lại.

## 10. Sau bản nghiệm thu 26/12 của Codex (chiều 26/12)

Làm theo thứ tự ưu tiên trong bản nghiệm thu. Chỉ trên nhánh thử. Bản chính, dữ liệu người học và các phim gốc giữ nguyên.

| Việc trong bản nghiệm thu | Nguyên nhân | Đã làm | Kiểm |
|---|---|---|---|
| Science 8 9.2 và Science 7 11.3: 9/32 lý do tự mâu thuẫn vẫn được điểm | Máy tự đọc hiểu câu viết tự do và bỏ qua những chữ nó cho là thừa. Vá xong nhóm này lại lộ nhóm khác: thêm 84 câu, rồi 100 câu sai được điểm | Đổi hẳn cách chấm: chỉ cho điểm ngay khi câu trả lời, từng chữ, gồm các câu đúng đã liệt kê. Câu khác thì học sinh chọn lý do, không mất lượt. Chỉ chọn rõ bể B mới bị chấm sai (CLOSED-REASON-01) | 128 ca của Codex ngày 25/12: đạt cả 128. Kiểm độc lập ba lượt, 1 500 câu sai viết tay và 34 000 câu ghép bằng máy: những câu còn lọt đã sửa và đưa vào phép thử, nay không câu nào được điểm; 110 000 câu đúng, không câu nào bị chấm sai. Đổi lại, câu đúng viết lạ phải chọn thêm lý do |
| Cùng loại ở nơi khác | 103 câu giải thích gõ tay khác trong phim Science 7–9 chấm theo từ khoá: “khối lượng đổi, trọng lượng giữ nguyên” được đủ điểm | Có đủ từ khoá thì học sinh chọn một trong ba câu xem mình muốn nói câu nào. Không dùng AI, không mất lượt (KEY-WORDS-01) | Một người đọc độc lập soát 103 dòng: 21 dòng có lỗi, đã sửa hết. `e2e_reason_step` 50/50 |
| ESL 2 4.5 và 6.2: lời giảng nói về thời tiết, hamster, chim, sai số bài | Phim của khoá Stage 2 cũ đứng trong bài khác chủ đề | Đoạn cuối hai phim thu và vẽ lại, đúng giọng của phim, đúng số bài. Ở 6.2 câu mời viết cũ giữ nguyên, thêm “Or write a sentence with cricket.” (OLD-LESSON-01). 413 ký tự | Đoạn đổi: 4.5 giây 145,6–161,8 (10%); 6.2 giây 61,7–66,2 và 150,1–165,6 (20 s, 12%). Mọi hình khác được chép nguyên |
| Science 7 Unit 14: chạm Mặt Trăng là xong nguyệt thực | Cả quỹ đạo là một chỗ đặt; điểm giữa của chỗ đó là Trái Đất, tính ra góc 0, tức “trong bóng Trái Đất”. Chạm lần hai vào chính Mặt Trăng kéo nó theo đầu ngón tay | Trên Trái Đất không phải chỗ đặt; chạm lần hai là đặt xuống đúng chỗ cũ, cho cả 78 thí nghiệm; Safari không còn tự đưa vật vào giữa (XP-MIDDLE-01) | Tái hiện bốn đường đi sai, sau sửa không đường nào xong. `e2e_exp` chạm 78/78 có thêm hai câu hỏi mới, nằm ngang 13/13, bàn phím 78/78. Kiểm độc lập 890 lượt chạm quanh Mặt Trăng: không lần nào ra nhật thực hay nguyệt thực sai |
| Bốn phim chưa đúng bản mới | 51 phim của mục 9 chưa lên kho thử nên cổng phát bản ngay trước | Không có gì để sửa trong mã. Thầy tải xong 53 phim ngày 26/12 | Từng tệp trùng bản gốc; 58/58 phim học thử mở đúng bản mới |
| Tài khoản có quyền và khoá chấm Unit Test thật | Chưa có tài khoản thử đăng nhập được | Lập một tài khoản mới trên bản thử, đi hết đường qua máy chủ thật | Chưa đồng ý: 403; chưa có khoá: 402; còn thiếu bài: 409; đủ bài: vào thi, nộp, có điểm và câu ôn. Phim của khoá đã có mở, khoá khác không. Thấy thêm và sửa một lỗi: máy chủ giữ danh sách câu cũ của 98 bài Science 3–6 (PACK-LISTS-01) |
| Đưa lên môi trường phát hành | Chưa được duyệt | Thầy Nghĩa cho đưa hết lên (26/12 23:18 giờ Tokyo); bản chính đổi lúc 22:28 giờ Việt Nam | `coordination.md` mục 26 |

Chưa sửa: khoảng 1 880 câu giải thích gõ tay trong Practice chỉ có rào chắn với các câu sai đã lưu. 77 phim khác còn đọc số bài cũ ở lời chào cuối; trên hình đã có dòng “This is lesson …”.
