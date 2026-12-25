# Bàn giao 25/12/2026: 20 mã còn trượt và phần bổ sung (nhánh `codex-fix-24dec`)

Theo “Sửa 20 mã còn trượt và kiểm lại bản thử ngày 25/12/2026”. Mốc so sánh “trước” là `d7b84f99`. **Chưa nhập staging, không đổi bản chính, không thu giọng, không đưa phim lên kho, không đụng dữ liệu người học.**

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app (máy chủ riêng `api-trial`). Đường dẫn dạng `#vw-4-1` mở đúng bài sau khi đã đăng nhập và chọn khoá, unit.
- Trang thử đã dựng xong với commit `2a258f08`; `api-trial` chạy mã của nhánh này, tự chấm lại 762 đề bằng đáp án của chính nó: 0 đề thiếu điểm.
- Đã thử thế nào: trình duyệt tự động trên bản chạy ở máy làm việc, với **dữ liệu mô phỏng và phim giả** (đúng độ dài, không có hình). Chưa mở trang thử bằng trình duyệt thật, chưa dùng tài khoản học sinh thật. Phần nào chỉ có mã thì ghi rõ.
- Tệp này nằm trong kho mã công khai nên không ghi đáp án của Unit Test.

## 1. 20 mã

| Mã | Chỗ xem | Trước (`d7b84f99`) | Sau | Phép thử (kết quả) | Commit | Phim |
|---|---|---|---|---|---|---|
| L31 | Khách, ESL 2, 3, 4, 5 → Unit 1 → 1.1 → Play | Nút chuyển sang Pause, đứng ở 0:00. ESL 2 có nút Start mở 1.0 đang khoá. Cổng phim đoán bài từ tên tệp: `e2/2-1` thành bài 2.1, `b1-1` bị từ chối (400) | Cổng tra danh sách `media/open.js` làm từ chính dữ liệu bài học: 58 phim mở cho khách, 124 cho tài khoản thường, còn lại vẫn khoá. Nút Start, Next, bản đồ và Course của khách mở đúng 1.1. Trình phát ghi “Loading the film…”, khi hỏng ghi “The film did not load.” và nút Try again; chỉ tua khi đã có độ dài; nhật ký chỉ ghi tên tệp và lý do | `test_media.mjs` (mọi phim của mọi bài), `e2e_film_load.py` 9/9, `e2e_guest_topic.py` 6/6 | 7673a31e | **Chỉ có mã. Bốn phim này chưa phát được trên trang thử**: trang thử hỏi cổng phim của bản chính, cổng đó chưa cập nhật (mục 3). Hỏi cổng như một khách, 25/12 12:10: 23/27 phim bài 1.1 được cấp liên kết; ESL 2 trả 401, ESL 3, 4, 5 trả 400 |
| T03 | Science 8 → 9.2, 28,47 s | 4 câu đúng bị loại, 7 câu sai được nhận trong 40 ca | Chỉ nhận lý do khi mọi ý trong câu là ý đúng đã biết và đúng bể. Câu chưa nhận ra: học sinh chọn lý do ở bước riêng, không mất lượt | 40 ca của Codex: 40/40; thêm 158 câu tự đặt; `stop_answers.mjs` 354 câu; `e2e_reason_step.py` 11/11 | bbe7d224, 2a258f08 | 0 s |
| T04 | Science 7 → 11.3, 112,11 s | 1 câu đúng bị loại, 3 câu sai được nhận | Như trên: xét đúng bóng nào, có phủ định hay không, hai ý không được trái nhau. Ví dụ 8%, 21%, 31% đổi cùng phim mới, chưa đổi ở trang thử | như T03 | bbe7d224 | 0 s |
| L34 | ESL 2 → 2.2 và Unit Test 2 | Người học xong bằng phim cũ: 35 XP thành 55 sau hai câu ôn. Hồ sơ thiếu bài vẫn được bật đồng hồ thi | 35 vẫn là 35. `start-test` hỏi cùng một bộ điều kiện với `submit-test` trước khi ghi giờ | `unit-gate.test.mjs` 10/10: hai hồ sơ đủ bắt đầu và nộp được, ba hồ sơ thiếu bị chặn, không có bản ghi giờ. `e2e_esl_jobs.py` 25/25; 48 ca Redo nằm trong `e2e_redo.py` 59/59 | 058d66cd | 0 s |
| E103 | ESL 8 → 6.7 | Trước giây 53,78 không chỗ nào nói Lan ở đâu | Từ 24,75 đến 51,3 s có dòng trên hình: “The account begins: ‘My name is Lan and I live in Bac Kan.’”. Dòng tắt trước khi câu hỏi hiện | `e2e_core_stops.py`: không mở Read | f750680b | 0 s |
| L10 | Math 1 → 9.2, thẻ 91,01 s | Hình chấm đứng yên nên đếm được ngay khi đoán | Bấm “Show the picture”, hình hiện 3 giây rồi ẩn. Bước đếm mới để hình lại | `e2e_film_cards.py` | f750680b | 0 s |
| L21 | Math 2 → 4.1 | Câu biểu đồ tranh 65,56 s bắt buộc, thẻ Carroll 85,6 s bỏ qua được | Câu biểu đồ tranh thành thẻ bỏ qua được, đúng giây cũ. Carroll thành hai câu của bài (85,6 và 85,9 s), xem đoạn 41,8–52,3 s của phim 9.2 trước | `e2e_core_stops.py`: học mới, học xong từ trước, học dở | f750680b | 0 s |
| L24 | Math 2 → 7.1, thẻ 81,04 s | Chỉ chọn 5 April | Viết ngày ra giấy, bấm “I wrote it”, rồi mới thấy lựa chọn | `e2e_film_cards.py` | f750680b | 0 s |
| L26 | Math 2 → 9.2 | Câu Carroll 58,34 s bắt buộc, biểu đồ tranh 76,92 s bỏ qua được | Đổi chỗ: biểu đồ tranh là câu của bài, Carroll là thẻ | `e2e_core_stops.py` | f750680b | 0 s |
| L28 | Math 2 → 10.2, thẻ 104,01 s | Cho sẵn ba phép tính | Tự viết đủ bốn phép với 57, 23, 34 ra giấy, rồi đối chiếu cả bốn, rồi tìm phép sai | `e2e_film_cards.py` | f750680b | 0 s |
| L30 | Math 2 → 13.1 | Bắt buộc câu bình 1 lít 60,65 s | Đọc nhiệt kế 25 °C là câu của bài (94,02 s). Câu 1 lít thành thẻ. Thẻ 300 g giữ ở 42,64 s, thêm câu “đo gì bằng °C” | `e2e_core_stops.py` | f750680b | 0 s |
| L37 | ESL 2 → 4.5 | Hai câu bắt buộc hỏi thời tiết; Grammar chỉ hỏi igh | Ba câu của bài: kite → i_e (47,31 s), fly → y (78,78 s), night → igh (144,84 s), đặt sau câu phim có chữ kite, sky. Hai câu thời tiết thành thẻ. Grammar hỏi đủ ba cách viết với high, like, my | `e2e_core_stops.py`, `film-cards.test.mjs` | f750680b | 0 s |
| L39 | ESL 2 → 6.2 | Hai câu bắt buộc hỏi thỏ và số thú cưng | Hai câu của bài: đếm chân dế (55,68 s), con nào là côn trùng (149,21 s). Thỏ và thú cưng thành thẻ | như L37 | f750680b | 0 s |
| L40 | ESL 2 → 7.4, Grammar | “These is …”, “Those is …” | “Use these for more than one thing here.”, “Use those for more than one thing over there.”; This và That cùng mẫu câu | `film-cards.test.mjs` | f750680b | 0 s |
| L46 | ESL 4 → 6.4, thẻ 121,38 s | Chỉ chọn câu | Thêm lượt tự nói hai câu looked like, sounded like với tranh mới (mây, cừu, sấm, trống), xong mới có câu mẫu | `e2e_film_cards.py` | f750680b | 0 s |
| L48 | ESL 4 → 8.4, thẻ 130,96 s | Lời mẫu có ngay | Kể lại ba ý theo ba tranh trước, bấm “I told the story” rồi mới thấy lời mẫu | `e2e_film_cards.py` | f750680b | 0 s |
| L54 | ESL 5 → 3.2, thẻ 111,59 s | Biểu tượng cửa và sơn, lý do cho sẵn | Tranh mới: cánh cửa vẽ trên tường gạch, nhìn như cửa mở ra vườn. Tự đoán và nêu một dấu hiệu, rồi tìm dấu hiệu, rồi mẫu “could … because …” | `e2e_film_cards.py` | f750680b | 0 s |
| L57 | ESL 5 → 6.1, thẻ 116,19 s | Chỉ hỏi so và also | Ghép đủ first, also, but, so với bốn chức năng | `film-cards.test.mjs` | f750680b | 0 s |
| U10 | Math 8 → Unit 5 → Unit Test A, câu 13 | 134° nằm ở góc nhọn | d = 134°, e = y, độ dốc 1,036; đáp án giữ nguyên | `align_coord_figs.test.mjs` đo góc trên chính hình vẽ | 02f017f1 | — |
| X2 | Science 4 → Unit 6 → phim hướng dẫn thí nghiệm | Hình và chữ đổi ở 21,467 s, tiếng “Goal” từ khoảng 20,91 s | Hình và chữ đổi ở 20,900 s | So từng gói: tiếng giống hệt; hình 0–499 và 750–1020 giống từng điểm ảnh | 02f017f1 | 0,57 s hình (17 khung), 0 s tiếng. Phát được trên trang thử |

## 2. Phần thêm trong lệnh

| Việc | Kết quả | Commit |
|---|---|---|
| Lời kết của phim làm theo danh sách bài cũ | Cả 79 phim (trong đó có 61 bài L): khi phim nói “Now practice lesson …” với số cũ, trên hình có dòng “This is lesson 4.5. Next: Practice 4.5.” đè đúng chỗ ghi số cũ. Không thu lại giọng. `e2e_film_cards.py` thử từng phim | f750680b |
| U08 · Math 7 Unit 6, đề A câu 12 | Đề 752 thành viên, hình 15/60 có ghi “picture only”. Khoá chấm và lời giải riêng đổi trong cùng lần triển khai của `api-trial`, không có trong kho mã | 02f017f1 |
| Tìm cùng lỗi ở chỗ khác | U10: thêm 7 câu ghi góc tù vào góc nhọn hoặc ngược lại (Math 7 5.2 hai câu, Math 9 5.1 bốn câu, đề cuối năm Math 9 một câu) và 3 câu dùng biểu thức: hình tự quay đúng phía. U08: đề B câu 12 và đề A câu 19 vẽ sai tỉ lệ mẫu, đã vẽ lại | 02f017f1 |
| Người học cũ của L21, L26, L30, L37, L39 | Bài đã xong vẫn xong, điểm giữ nguyên, câu đã trả lời không hiện lại. Bài học dở chỉ phải trả lời câu mới | f750680b |

## 3. Chờ thầy Nghĩa quyết định

1. **Cổng phim của bản chính** (hàm `media`): cần cập nhật thì L31 mới phát được trên trang thử. Chi tiết gửi riêng thầy Nghĩa.
2. 49 phim đã sửa: chưa vào kho thử, trang thử vẫn phát phim cũ. Dữ liệu bài đi kèm, đã nối với 20 mã này, ở nhánh `films-24dec` (`454eba6d`).
3. Sáu bài Science vượt mức 30 giây hoặc 15%: Science 7 11.3 và 13.1, Science 8 1.1 và 6.2, Science 9 5.1 và 13.1. Không làm thêm gì.
4. Science 7 9.4, 122,65 s: câu “Watch two clear solutions mix.” cần thu giọng.
5. X6 · Science 8 Unit 4: bản nháp chờ thay tệp.
6. T02: có nhận thêm cách viết khác hay không.

Khi nhập staging: máy chủ `api` của staging phải lên cùng lúc với trang, và gói khoá riêng phải đổi câu U08 trong cùng lần đó.

## 4. Chạy lại

```
node tools/write-config.mjs && node tools/dev-server.mjs &
python3 tests/e2e_core_stops.py      # câu của bài, thẻ bỏ qua được, chữ trên hình (PHONE=1: điện thoại)
python3 tests/e2e_film_cards.py      # 54 bài có thẻ, 79 phim ghi số cũ (585 phép thử)
python3 tests/e2e_reason_step.py     # T03, T04
python3 tests/e2e_esl_jobs.py        # L34
python3 tests/e2e_film_load.py       # phim không về, thử lại
node --test tests/film-cards.test.mjs; node tests/unit-gate.test.mjs; node tests/stop_answers.mjs; node tests/align_coord_figs.test.mjs; node tests/test_media.mjs
```

Trượt từ trước, không do nhánh này (staging `42c50159` cũng trượt): `align_maths_marker` 1/14 118 ca (“20 °C”, đã sửa ở `marker-celsius-24dec`), `align_science_marker` 1/5 761 ca (`u2s5n15`), `e2e_progress.py` và đoạn cuối `e2e_sfx.py` (viết cho đề và phòng thi trước ngày 22/12).

Hồi quy cùng ngày: `e2e_transcript` 27 khoá, 1 240 phim, 5 254 câu dừng; `e2e_mobile` 136/136; `e2e_eut` 12/12; `e2e_vgate` 8/8; `e2e_landing` 15/15; `e2e_listen_play`, `e2e_device`, `e2e_ut_print`, `e2e_para`, `e2e_esl_s1_tap` đều đạt.
