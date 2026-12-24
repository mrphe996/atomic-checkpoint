# Bàn giao sửa lỗi theo bản kiểm định 24/12/2026 (nhánh `codex-fix-24dec`)

Cập nhật lần 3, rạng sáng 25/12. Nhánh làm từ staging `42c50159`; **chưa nhập staging, chưa đưa gì lên bản chính**, không đụng dữ liệu người học. Không tự chấm lại điểm phim: chờ Codex.

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app (cơ sở dữ liệu của staging, máy chủ riêng `api-trial`; hàm `api` của staging không đổi).
- **Từng mã một dòng** (trước, sau, commit, chỗ xem): [`ban-giao-24dec-tung-ma.md`](ban-giao-24dec-tung-ma.md).

## 1. 156 mã “Sửa” của bản đối chiếu

| Nhóm | Mã | Số | Tình trạng |
|---|---|---|---|
| Trình phát, chấm câu gõ, ôn lại, khoá Unit Test | T01–T04, R01–R04, L34 | 9 | Xong ở lần 2 (mục 2) |
| Phim: lời, phụ đề, hình | các mã E, M, S | 66 | 49 phim đã sửa xong; **trang thử vẫn phát phim cũ** (mục 3) |
| Phim làm theo danh sách bài cũ | L01–L62, M74, M82 | 63 | Xong, xem trên trang thử |
| Unit Test | U09–U17 | 9 | Xong, xem trên trang thử |
| Unit Test | U08 | 1 | Chờ: đề và khoá chấm riêng trên máy chủ phải đổi cùng lúc, gói khoá chấm không có trên nhánh |
| Câu hỏi, không đổi phim | E103 | 1 | Xong |
| Phim hướng dẫn thí nghiệm | X1a, X1b, X2, X3a, X3b, X4 | 6 | Xong, phim mới có trên trang thử |
| Phim hướng dẫn thí nghiệm | X6 | 1 | Bản nháp, chờ duyệt thay tệp |

46 mã “Chờ” và 10 mã “Giữ” không đụng tới. Tệp này và bảng từng mã nằm trong kho mã công khai, nên không ghi đáp án của Unit Test.

## 2. Lần 1 và 2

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

**Máy chủ của trang thử, gọi qua mạng ngày 25/12, 00:23:** `api-trial/health` trả 200, 762 đề, đáp án đúng thì đề nào cũng đủ điểm, gói đáp án cùng mã băm với `api` của staging; nộp bài khi chưa đăng nhập bị từ chối (401). Thử khoá Unit Test bằng ba hồ sơ thật (mới, cũ, thiếu Practice) còn chờ một trình duyệt đang đăng nhập; `unit-gate` 8/8 chạy cùng mã đó với cơ sở dữ liệu giả.

## 3. Phim

- Danh sách thay đổi: `content/authoring/film_swaps.py` (44 phim) và `PATCHES` trong `tools/film_patch.py` (7 phim); hai phim nằm trong cả hai, nên có 49 phim. Mỗi câu ghi rõ giây bắt đầu, giây tắt tiếng cũ, phụ đề và hình.
- Cách làm: vẽ lại cảnh bằng đúng mã của ngày làm phim, so bản cũ với bản mới rồi chỉ thay các ô hình khác nhau; tiếng chỉ thay trong khoảng tắt tiếng. Độ dài phim, giây dừng và giọng đọc cũ còn nguyên.
- Đo lại trên 49 tệp hoàn chỉnh, so với phim đang phát: số hình và độ dài bằng nhau ở cả 49 phim; ngoài các nhóm hình có sửa, hình trùng từng byte; ngoài các câu đã thay, tiếng trùng phim cũ. Hình đổi 785 giây trên 12.490 giây (6,3%), tiếng đổi 428 giây (3,4%). Từng phim đổi đúng giây nào: bảng F của tệp từng mã.
- Giọng: 7.268 ký tự trên hạn mức 12.000 thầy Nghĩa duyệt tối 24/12.
- Đã kiểm: xem hình trước và sau của từng đoạn, nghe lại bằng máy nhận dạng giọng nói, đo khoảng lặng ở hai đầu mỗi câu mới, dò phụ đề và mảnh hình cũ còn sót. Chưa có người nghe trọn phim.
- Xem: bốn video ghép các đoạn đã sửa (ESL, Maths, Science 1, Science 2), gửi riêng cho thầy Nghĩa; cột “Xem ở đâu” của bảng từng mã ghi phút giây. Phim không để trong kho mã công khai.
- Lời, phụ đề, mục lục và câu dừng đi theo phim mới nằm ở nhánh `films-24dec` (`7436adca`); chỉ nhập khi phim đã có trong kho. Bản xem trước của nhánh đó gọi tên phim chưa có, nên đừng dùng để kiểm phim.
- Quá 30 giây hoặc 15% phim, cần duyệt riêng: **Science 7 11.3** (39,6 giây; đoạn S20–S21 dài 24,2 giây đã duyệt, câu S19 thêm 15,4 giây), **Science 7 13.1** (36,6 giây), **Science 8 1.1** (37,3 giây), **Science 8 6.2** (22,6 giây, 17,6%), **Science 9 5.1** (25,8 giây, 26,2%), **Science 9 13.1** (28,3 giây, 20,0%). Lời mới chỉ 3–16 giây mỗi phim; phần còn lại là nhãn, thẻ chữ hoặc phụ đề đã sửa phải đứng đến hết cảnh. ESL 1 8.2 (32,1 giây) đã duyệt.

## 4. Cần thầy Nghĩa quyết định

1. **Đưa phim đã sửa vào kho riêng của dự án staging.** Tối 24/12, 22:08, bộ kiểm tra an toàn tự động chặn cách chuyển qua nhánh GitHub tạm và địa chỉ công khai của hàm `media-in` (“Unauthorized Access”); chưa có gì chạy. Đề nghị: tải thẳng từ máy Mac của thầy, khi thầy nhắn đồng ý. Sau đó chỉ còn đổi biến `VIDEO_GATE` của riêng nhánh thử sang cổng `media` của staging (đã dựng: đọc kho thử trước, rồi mới tới kho chính) và nhập `films-24dec` vào nhánh thử.
2. Sáu phim quá ngưỡng ở mục 3: duyệt bản đã sửa hay không.
3. X6: thay tệp phim hướng dẫn “Build an atom” bằng bản nháp.
4. U08: đổi số liệu trong đề và khoá chấm trong cùng một lần triển khai máy chủ, theo đúng đề nghị của Codex.
5. T02: nhận thêm “O-negative”, “group O negative”, “blood group O negative”.
6. Science 7 9.4, 122,65 s (“Now mix two clear solutions…”): thêm câu “chỉ xem” thì cả phim đổi 33,6 s.

## 5. Tìm thấy thêm, chưa sửa

- Cùng kiểu lỗi ở chỗ bản kiểm định không nêu: ESL 6 6.1 (397,9 s, “Interested always goes with in”); phim ESL 7 Unit 1 (“one vowel and one consonant”); phim Science 7 Unit 12 (“Without gravity, astronauts…”); Maths 7 4.3 và Maths 8 3.1 (137,5 s, “a number less than 1”); Science 7 10.4 (126,0 s); lời nghe thu sẵn của ESL 3 Unit 4.
- 22 phim hướng dẫn thí nghiệm khác dùng chung khung “fair test”: mã đã giữ lựa chọn 2 giây, nhưng phim cũ vẫn chỉ hiện khoảng 0,3 giây. Sáu hướng dẫn (Science 4 Unit 2, 4, 5; Science 5 Unit 2, 5, 6) cũng mở bảng mới trước lời như X2, chưa đo.
- **536 câu giải thích có thể nhận câu đảo nghĩa** như T04 cũ (đo bằng máy trên 1.986 câu, là mức trên). Danh sách: `node tools/marker_scan.mjs --reversed stage8-`.
- Lời thí nghiệm nên có “chỉ xem / giáo viên làm mẫu”: Science 7 8.1 (173,60 s), 6.2 (194,29 s), Science 9 1.1 (219,06 s), 7.2 (108,24 s).
- Nếu dựng lại một phim từ kịch bản: các hình mới (cân, quỹ đạo, bóng đèn, heli, băng, vùng nóng chảy, mũi tên thuỷ triều, kính màu và kính mờ) chỉ có trong `film_swaps.py`.

## 6. Chạy lại

```sh
node tools/write-config.mjs && node tools/dev-server.mjs &      # trang cục bộ, dữ liệu mô phỏng
python3 tests/e2e_transcript.py; python3 tests/e2e_redo.py; python3 tests/e2e_esl_jobs.py; python3 tests/e2e_guest_topic.py; python3 tests/e2e_film_cards.py
node tests/stop_answers.mjs; node tests/unit-gate.test.mjs; node tests/science_safety.test.mjs
node --test tests/exp_facts.test.mjs tests/film-cards.test.mjs tests/public-tests.test.mjs
python3 content/authoring/film_swaps.py      # kiểm giờ và liệt kê mọi câu đã thay
```

Kết quả trên nhánh thử (`f8e562b0`, 25/12, trình duyệt thật với dữ liệu mô phỏng):

| Phép thử | Kết quả |
|---|---|
| `e2e_transcript` | 31/31 (1.240 phim, 5.252 câu dừng) |
| `e2e_film_cards` (tên bài, 55 thẻ) | 486/486 |
| `e2e_mobile` (điện thoại) | 136/136 |
| `e2e_redo` | 59/59 |
| `e2e_esl_jobs` | 22/22 |
| `e2e_guest_topic` | 5/5 |
| `stop_answers` | đạt: 153 câu trả lời cho bốn câu, 98 chữ cái lạ ở 6.439 câu gõ |
| `exp_facts`, `film-cards`, `public-tests`, `science_safety`, `unit-gate` | 8/8, 4/4, 10/10, đạt, 8/8 |
| `study-core`, `practice-levels`, `learner-marking`, `learner-leftovers`, `primary-content`, `library`, `science-reasoning` | 6/6, 6/6, 14/14, 6/6, 6/6, 2/2, 4/4 |

Kết quả trên nhánh `films-24dec` với đủ 49 phim đã sửa (máy cục bộ): cả 49 bài mở đúng phim mới, đúng độ dài, và 120 câu mới có trong dữ liệu bài lẫn tệp phụ đề, đúng giây. `e2e_sci_video` cho Science 7 11.3, Science 8 6.2 và Science 9 5.1, trên máy tính và điện thoại: 212/212. `e2e_transcript` cho cả 27 khoá: không lỗi. `e2e_guest_topic`: 5/5.

Khi phim đã ở trong kho, kiểm phần không sửa bằng cách so mã băm của từng hình giữa phim cũ và phim mới:

```sh
ffmpeg -v error -i phim.mp4 -map 0:v -c copy -bsf:v h264_mp4toannexb,filter_units=remove_types=6-8 -f framemd5 -
```

## 7. Trước khi nhập vào staging

- Triển khai lại hàm `api` của staging cùng lúc với giao diện: mã cũ đi với dữ liệu mới sẽ chặn nhầm người học ESL 2 Unit 2 (3 trong 8 ca). Gói đáp án không đổi.
- Phim: trang staging và bản chính cùng đọc kho phim của bản chính. Trước khi nhập `films-24dec` vào staging phải tải 49 tệp mới lên kho đó (tên mới, không đè tệp cũ); việc này cần thầy Nghĩa duyệt riêng. Thiếu phim thì trang sẽ gọi tên phim chưa có.
- Sau khi nhập: gỡ biến `API_BASE` của nhánh trên Vercel và đổi `api-trial` thành bản rỗng 410.
