# Bàn giao nhóm 2, đêm 25 rạng 26/12/2026 (nhánh `codex-fix-24dec`)

Mốc “trước” là `47999d29`. Làm theo lệnh 25/12 22:37 (tăng số người làm, ưu tiên lỗi còn mở của bản kiểm định gần nhất, kiểm độc lập song song). **Chưa nhập staging. Bản chính chỉ đổi hàm `media`, thầy Nghĩa đã đồng ý. Không thu giọng. Không đụng dữ liệu người học.** Tệp này công khai nên không ghi đáp án Unit Test.

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app
- Cách kiểm: **TĐ** = trình duyệt tự động, người học mô phỏng, phim giả đúng độ dài; **MÃ** = chạy thẳng trên mã và dữ liệu; **THẬT** = gọi trang và máy chủ thử đang chạy. Chưa có điện thoại thật, học sinh thật.

## 1. Phim

| Việc | Trước | Sau | Kiểm |
|---|---|---|---|
| 49 phim đã sửa | Chưa lên kho nào | Thầy Nghĩa tải lên kho riêng của dự án staging qua máy của mình (đồng ý 25/12 23:00). 49/49 tệp đúng chỗ. Cổng phim thử tìm trong kho này trước, không có mới hỏi cổng bản chính | THẬT: phim học thử mở, phim trả phí trả lời “cần đăng nhập”, tên lạ báo không có |
| 14 phim vẽ lại vài giây hình | Mảnh của khung khác nằm chồng lên hình, dòng điện chạy khi mạch hở, “now” nằm trong quá khứ | Vẽ lại đúng những giây đó, giữ lời, phụ đề, độ dài. Tên tăng một số (`…-4.mp4`) vì tệp trong kho không ghi đè | So từng khung: ngoài đoạn mã hoá lại, mọi khung và mọi gói tiếng giống hệt |
| Cổng thử khi 14 tệp chưa tới | – | Phát bản đầu của chính phim đó, tự đổi khi tệp mới tới (chỉ ở hàm `media` của staging) | THẬT |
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
| **Thí nghiệm không làm xong được** | Vật được chạm nhảy vào góc bàn ở 71/78 thí nghiệm; 62 chỗ đặt chỉ nhận kéo thả. Chạm trên điện thoại: tối đa 38/78 làm xong; chỉ bàn phím: 5/78; Science 4 Unit 2 và Science 5 Unit 5 không làm xong bằng cách nào. Chưa xong thí nghiệm thì chưa vào được Unit Test | Sửa ở bộ dùng chung và 27 thí nghiệm. Nay chạm, kéo, bàn phím, điện thoại nằm ngang: 78/78 | `e2e_exp`: máy chơi hết 78 thí nghiệm bằng đúng các bước “Show me”; TĐ |
| Điểm bị giảm | Đúng ở Question Bank rồi sai ở Practice, ở lớp học hay phòng chạm Stage 1–2: mất tối đa 10 | Điểm đã nhận không bao giờ giảm. Bản ghi cũ giữ nguyên, không cộng không trừ | 200 000 bản ghi giả: 0 lần giảm; hai máy; MÃ, TĐ |
| Đáp án lộ dưới câu hỏi | Phụ đề vẽ trong phim đọc được dưới thẻ câu hỏi (888 phim) | Lớp che đậm hơn | `e2e_core_stops`; TĐ |
| “Keep watching” nằm dưới mép màn hình | Mọi phim, máy tính xách tay; trên điện thoại cả lời giải thích sau câu sai | Trang tự đưa phần vừa hiện vào tầm nhìn | `e2e_sci_video` 296, `e2e_core_stops`; TĐ |
| Toàn màn hình trên iPhone | Khung nằm lệch trong trang, nút thoát ngoài màn hình; bấm Back xong trang sau không cuộn được | Khung phủ đúng màn hình, trang sau cuộn được | Trình duyệt bỏ lệnh toàn màn hình như iPhone; TĐ. Chưa thử Safari thật |
| Bảng tuần hoàn trong phòng thi | Cột 1–6 không cuộn tới được trên điện thoại, iPad đứng | Bắt đầu từ cột 1 | `e2e_progress`; TĐ |
| Đăng nhập ở máy khác | Phòng luyện tập và phòng thi vẫn mở, làm tiếp không được lưu | Phòng tự đóng, trang đăng nhập nói lý do | `e2e_device` 10/10; TĐ |
| Câu đúng bị chấm sai | “20 °C”, “g per cm³”, “80 cm”, “about 8 hours”, “It is 45” trong phim… | Bộ chấm và danh sách câu trả lời của 357 câu gõ trong phim | Mục 4 |
| Câu sai được chấm đúng | “not steel”, “steel and aluminium”, “30 km” cho câu hỏi vận tốc | Phủ định và nêu cả hai đáp án không được điểm | Mục 4 |
| Câu hỏi hỏi điều phim chưa nói, hoặc khác điều lời nói vừa hỏi | 10 và 17 bài Science 7–9 | Hỏi đúng điều vừa nói; câu đổi đáp án có mã riêng, bài đã xong vẫn là đã xong | `film-cards.test.mjs`; MÃ |
| Câu hỏi thiếu bảng, đồ thị, số liệu | 16 câu cần bảng hay đồ thị bị thẻ che; MATHS142 | Bảng, đồ thị, số liệu nằm ngay trên câu hỏi | HIDDEN-TABLE-01; MÃ |
| Lời sau câu sai không khớp | “What is its main job?”, “does this cell need it?” ở hơn 1 200 câu không liên quan | Lời chung đúng nghĩa | `learner-marking.test.mjs`; MÃ |
| Lời giới thiệu không đúng | Trang giới thiệu hứa mỗi câu sai có “a similar question”: chỉ đúng với 31 câu | Nói đúng cách làm việc: gợi ý, lần thử thứ hai, rồi lời giải từng bước (năm ngôn ngữ) | Đọc |
| Tập ghi chú in tiếng Anh 6–9 | 134 câu hỏi về bài đọc mà tập in không có đoạn văn; vài quy tắc cũ | Đoạn văn đứng trên câu hỏi, câu chữ đúng. In lại cùng đợt phát hành | `check_books.py`; MÃ |

## 4. Bộ chấm

MARKERROUND

## 5. Người kiểm độc lập

Không tham gia sửa. Lượt này tìm 2 lỗi nặng (nút “Keep watching”, toàn màn hình iPhone), 6 lỗi vừa, còn lại nhỏ. Tất cả đã sửa, trừ các việc ở mục 6. Hai dòng trên hình bị mất khi ghép ba nhánh cũng do người kiểm phát hiện; nay `film_cards.py` dừng lại nếu một dòng sắp bị bỏ.

QAFINAL

## 6. Chưa đóng

| Việc | Vì sao | Cần gì |
|---|---|---|
| 14 phim vẽ lại chưa vào kho | Chờ tải lên | Thầy Nghĩa tải thư mục `CamDay-phim-ve-lai` |
| 74 câu cần thu lại giọng, 4 126 ký tự (31 câu nên thu ngay: 1 713) | Lời nói sai hoặc quá hẹp; trên hình đã có dòng đúng | Thầy Nghĩa duyệt câu và ký tự |
| Sáu phim Science vượt 30 s hoặc 15% | Vượt mức cho phép | Thầy Nghĩa |
| T02, câu về máu ở Science 8 2.3 | Lệnh yêu cầu giáo viên duyệt | Giáo viên môn |
| Sách in | 171 tập khác bài học hiện tại, phần lớn từ các đợt trước | In lại và đưa lên kho tài liệu cùng đợt phát hành |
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

KETQUA
