# Bàn giao sửa lỗi theo bản kiểm định 24/12/2026 (nhánh `codex-fix-24dec`)

Cập nhật lần 2, tối 24/12, sau bản kiểm tra lại của Codex trên `65ca6b87`. Nhánh làm từ staging `42c50159`; **chưa nhập staging, chưa đưa gì lên bản chính**, không đụng dữ liệu người học. Tín dụng giọng đọc đã dùng: **0**. Phim MP4 đã đổi: **0**. Không tự chấm lại điểm phim: chờ Codex.

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app (cơ sở dữ liệu của staging).
- Từ lần này trang thử có máy chủ riêng: hàm `api-trial` chạy quy tắc của nhánh (ghim `0fe6cd7e` → `3e1a812d`). Hàm `api` của staging không đổi.

## 1. Từng mã, trước và sau

“Trước” là bản `65ca6b87` Codex đã kiểm.

| Mã | Chỗ xem trên trang thử | Trước | Sau | Commit | Phép thử |
|---|---|---|---|---|---|
| T01 bàn phím | Bài có phim bất kỳ → Transcript | Dòng lời chỉ bấm được bằng chuột | Phím Tab tới từng dòng, Enter hoặc phím cách để tua; danh sách giữ chỗ và tiêu điểm khi phim chạy. Vẫn 0 dòng lộ sau câu dừng | 0be86667, 3e1a812d | `e2e_transcript` 31/31: 1.240 phim, 5.252 câu dừng. Trình duyệt thật: ESL 2 1.1, khách |
| T02 | Science 8 → 2.3, 182,45 s | 25/25 | 25/25, giữ nguyên câu và sáu cách viết | 0be86667 | `stop_answers`, `verify-targets.cjs` |
| S35 phần chữ | Science 8 → 2.3: Read, r07, p18, n11, a05 | Nói máu O âm an toàn cho mọi người | Chỉ nói hồng cầu, nhóm ABO/Rh, luôn kiểm tra hòa hợp. Sửa thêm p11, nhãn trong hình và vở in trang 18–19. Read dạy cụm “ABO/Rh type” trước khi câu dừng dùng nó | 3e1a812d | `tools/wording_repairs.py`, `primary-content`, `library` |
| T03 | Science 8 → 9.2, 28,47 s | “Tank A because it is shallower” được tính đúng | Có nêu lý do thì lý do phải là độ sâu; lý do sai có lời nhắc riêng. 16/16 cũ giữ nguyên | 3e1a812d | `stop_answers`, `verify-targets.cjs` |
| T04 | Science 7 → 11.3, 112,11 s | 1/4 | 4/4. Thêm: câu đảo nghĩa viết bằng “It is more efficient” ở câu sau cũng bị loại; sai chính tả “efficent” vẫn nhận | 3e1a812d, 0e149418 | `stop_answers` (61 câu trả lời), `verify-targets.cjs` |
| R01–R04 | ESL 4 → 2.2; ESL 5 → 6.5; Redo | Lịch sử cũ 20/24 | Lịch sử cũ 24/24, dữ liệu mới 24/24: **48/48**. Chỉ đọc lịch sử, không ghi lại | 3e1a812d | `redo-test.mjs`, `e2e_redo` 59/59 |
| L34 màn hình | ESL 2 → 2.2 Jobs, người đã học xong phim cũ | 0/2, nút hoàn thành khóa, không có đường sang Practice | Bài vẫn là đã xong, Practice mở, hai câu mới là phần ôn tùy chọn, không cộng điểm | 3e1a812d | `jobs-check.cjs`, `e2e_esl_jobs` 22/22 (máy tính và điện thoại) |
| L34 máy chủ | Unit 2 Test của ESL 2 | Máy chủ cũ báo thiếu video 2.2 | Hồ sơ mới: mở (201). Hồ sơ cũ: mở (201). Thiếu Practice: vẫn chặn (409, thiếu 11 câu Core). Chưa xong bài: vẫn chặn (409) | 3e1a812d, 0fe6cd7e, 69152f7f | `unit-gate` 8/8 trên mã máy chủ thật, cơ sở dữ liệu trong bộ nhớ; `gate.cjs` fix-to-fix trống |
| Khách học thử | ESL 1 và ESL 2 → 1.1 | Đòi xong 1.0, mà 1.0 khóa với khách | Bài mời học thử mở được ở cả 27 khóa; bài khác vẫn khóa; tài khoản thường vẫn theo thứ tự | 3e1a812d | `e2e_guest_topic` 5/5. Trình duyệt thật: ESL 2 1.1 |

Các mục đã đạt từ lần 1 giữ nguyên: T01 chống lộ lời giải, mã riêng của bốn câu R01–R04, “point B” của Maths 6 17.2 (0be86667), bài Jobs có tranh (8dd3e147).

## 2. Bản nháp không tiếng, chờ duyệt giọng đọc

Tệp nháp gửi riêng cho thầy Nghĩa, không để trong kho mã công khai. Tạo lại: `python3 tools/film_patch.py <phim.mp4> <mã> <ra.mp4>`; mỗi bản có 10 s phim gốc trước và sau; dòng đỏ “DRAFT” chỉ có trong nháp.

| Mã | Phim, đoạn | Lời mới | Hình đổi | Ký tự |
|---|---|---|---|---|
| S04 | Science 4 2.3, 107,72–110,60 s | “Never touch a hot bulb.” | 2,9 s (1,9%): bàn tay rời bóng đèn | 23 |
| S05 | Science 4 6.3, 58,29–59,76 s | “Look at the diagram.” | 1,5 s (0,9%): chỉ phụ đề | 20 |
| S17a–c | Science 7 9.4, 138,67–168,41 s | Đúng câu chữ của lệnh | 29,8 s (10,8%): phụ đề, nhãn “WATCH ONLY” | 214 (239 nếu theo mục 3.2) |
| S35a–b | Science 8 2.3, 171,98–191,00 s | “Doctors may use O negative red cells in emergencies. Compatibility checks still matter.” · “AB positive patients can receive red cells from all eight common ABO and Rh types.” | 19,0 s (7,5%): nhãn hồng cầu, thẻ câu dừng, ô ghi chú AB dương | 169 |
| E00–E02 | ESL 1 8.2, 340,13–371,91 s | “The green man is on. We check the cars have stopped. We cross with a grown-up.” · “You checked with a grown-up.” Giữ hai lượt nhắc lại và câu khen | 32,1 s (7,0%): đèn người đi bộ, xe đã dừng, người lớn dắt tay | 106 (thu một lần, dùng hai lượt) |
| Science 6 2.2 | 40,98–44,18 s (dòng WAIT thứ ba) | “One end of this metal rod is in a flame.” | 3,2 s (1,5%): chỉ phụ đề | 40 |
| S20–S21 | Science 7 11.3, 38,07–53,89 s | Đúng câu chữ của lệnh: 8%, 21%, 31% | 24,4 s (20,6%): ba thanh mới, chú thích “visible light / not visible light”, không hiện 92 trước câu hỏi | 167 |
| L34 | Câu của thẻ tranh Jobs | “She uses a hose.” | 0 | 16 |

Tổng 755 ký tự (780 với câu S17a dài hơn). Giọng: Science 4 Captain Shelly; Science 7 và 8 Alice (đo dấu giọng, không phải Alex); ESL 1 Puddle; Science 6 Pip.

Khi có giọng, làm trong cùng một lần: thay đoạn trong phim, dòng lời và SRT; bỏ đúng dòng WAIT của `tests/science_safety.test.mjs`; thử lại k5 của 9.4 và k7 của 2.3. Riêng S20–S21 đổi cùng lúc:

- k2: “In this example, a tungsten bulb turns 8% of its electrical energy into visible light. What percentage does not become visible light?” Đáp án 92; nhập 8 thì nhắc “8% is the visible light.”; lời giải “100% − 8% = 92% does not become visible light.”
- k3: 8%, 21%, 31%; lời giải “In these examples, 8%, 21% and 31% become visible light. Actual lamps vary.”
- k7: lời giải mẫu dùng 8% (cách chấm đã nhận cả 15% và 8%). Read: bỏ câu nhắc không dùng số 15%, 80%, 90% của phim.

## 3. Cần thầy Nghĩa quyết định

1. Hạn mức giọng: 780 ký tự cho tất cả bản nháp, xin trần 2.000 để thu lại câu chưa đạt.
2. S17a: lệnh bỏ “lighted splint” nhưng câu k5 hỏi đúng cụm này. Đề nghị “Watch only. These tests are for trained teachers. A lighted splint gives a squeaky pop: that means hydrogen.”
3. Hai đoạn vượt mức phải duyệt riêng (30 s hoặc 15% phim): E00–E02 32,1 s; S20–S21 20,6%.
4. L34: tính bài Jobs là đã học khi trẻ làm xong hai câu của thẻ tranh.
5. T02, đề xuất tách riêng: nhận thêm “O-negative”, “group O negative”, “blood group O negative”.
6. Science 7 9.4, 122,65 s (“Now mix two clear solutions…”): thêm câu “chỉ xem” thì cả phim đổi 33,6 s.

## 4. Tìm thấy thêm, chưa sửa

- **536 câu giải thích có thể nhận câu đảo nghĩa** như T04 cũ: đổi một từ so sánh trong lời giải mẫu (more thành less) mà vẫn đủ điểm. Đếm bằng máy trên 1.986 câu, là mức trên, cần đọc từng câu. Science 7: 141, Science 8: 139, Science 9: 74, Science 5–6: 21, Maths 7–9: 118, Maths 3–6: 43. Danh sách: `node tools/marker_scan.mjs --reversed stage8-`.
- Lời thí nghiệm nên có “chỉ xem / giáo viên làm mẫu”: Science 7 8.1 (173,60 s), 6.2 (194,29 s), Science 9 1.1 (219,06 s), 7.2 (108,24 s).
- 142 trong 212 dòng của bản kiểm định chưa xử lý.

## 5. Chạy lại

```sh
node tools/write-config.mjs && node tools/dev-server.mjs &      # trang cục bộ, dữ liệu mô phỏng
python3 tests/e2e_transcript.py; python3 tests/e2e_redo.py; python3 tests/e2e_esl_jobs.py; PHONE=1 python3 tests/e2e_esl_jobs.py; python3 tests/e2e_guest_topic.py
LESSONS=8:2:2.3,8:9:9.2,7:11:11.3 python3 tests/e2e_sci_video.py
node tests/stop_answers.mjs; node tests/unit-gate.test.mjs; node tests/science_safety.test.mjs
```

Kết quả 24/12, 20:41–21:10: `e2e_transcript` 31/31 · `e2e_mobile` 136/136 · `e2e_family` 84/84 · `e2e_redo` 59/59 · `e2e_esl_jobs` 22/22 hai lần · `e2e_guest_topic` 5/5 · `e2e_esl_s2_tap` 8/8 · `e2e_esl_grammar_kids` 56/56 · `e2e_sci_video` 212/212 · `stop_answers` 153 câu trả lời · `unit-gate` 8/8.
Hai phép thử chấm điểm còn mỗi bài một ca sai có từ trước trên staging (m8u11s4n06 “20 °C”, u2s5n15); bản sửa nằm ở nhánh `marker-celsius-24dec` đang chờ duyệt.

**Chưa thử:** gọi `api-trial` qua mạng bằng tài khoản thử (chưa có hồ sơ thử trên cơ sở dữ liệu của staging). `unit-gate` chạy đúng mã `submit-test` của máy chủ nhưng với cơ sở dữ liệu giả.

## 6. Trước khi nhập vào staging

- Triển khai lại hàm `api` của staging cùng lúc với giao diện: mã cũ đi với dữ liệu mới sẽ chặn nhầm người học ESL 2 Unit 2 (3 trong 8 ca). Gói đáp án không đổi.
- Sau khi nhập: gỡ biến `API_BASE` của nhánh trên Vercel và đổi `api-trial` thành bản rỗng 410.
