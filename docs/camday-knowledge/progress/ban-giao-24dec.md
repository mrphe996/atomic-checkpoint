# Bàn giao sửa lỗi theo bản kiểm định 24/12/2026 (nhánh `codex-fix-24dec`)

Nhánh làm từ staging `42c50159`. Chưa nhập vào staging, chưa đưa gì lên bản chính, không đụng dữ liệu người học. Không tự chấm lại điểm phim: chờ Codex kiểm định độc lập.
Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app (dùng cơ sở dữ liệu thử của staging).
Tín dụng giọng đọc đã dùng: **0**. Phim MP4 đã đổi: **0**.

## 1. Đã sửa, không đụng MP4 (mục 1–5)

| Môn · Stage · Unit · bài | Mã lỗi | Trước | Sau | Mốc | Phim đổi | Phép thử | Commit |
|---|---|---|---|---|---|---|---|
| Mọi môn · 1.241 bài có phim | T01 | Lượt học đầu, tab Transcript hiện toàn bộ lời; 1.895 mốc có đáp án ngay dòng sau | Chỉ hiện lời đến câu dừng đang chờ, kèm dòng “More words open after the next pause question.”; học xong hoặc ôn lại thì hiện đủ | 5.254 điểm dừng | 0 s | `tests/e2e_transcript.py` 28/28 | 0be86667 |
| Science 8 · U2 · 2.3 | T02 | “Which blood group is the universal donor?”; nhận cả “A negative”; lời giải “can be given to anyone” | “Which ABO/Rh type is called the universal red cell donor?”; chấm chặt, giữ đúng 6 cách viết cũ; lời giải “O negative red cells may be used in emergencies. Compatibility checks still matter.” | 182,45 s | 0 s | `tests/stop_answers.mjs`, `tests/e2e_sci_video.py` | 0be86667 |
| Science 8 · U9 · 9.2 | T03 | “Tank B” được chấm đúng | Chỉ nhận A, tank A, “Tank A has the greater pressure” và câu có lý do sau “because” | 28,47 s | 0 s | như trên | 0be86667 |
| Maths 6 · U17 · 17.2 (ngoài danh sách, cùng lỗi T03) | – | “point A”, “point C” được chấm đúng thay cho “point B” | Chấm chặt | câu m6u17s2n02 | 0 s | `tests/stop_answers.mjs` | 0be86667 |
| ESL 4 · U2 · 2.2 | R01, R02 | Mã `e4u02s1k01`, `e4u02s1k02` trùng bài 2.1: sai một câu, danh sách làm lại hiện câu của bài kia | Mã riêng `e4u02s2k01v2`, `e4u02s2k02v2`; danh sách làm lại đọc theo bài và điểm dừng; lịch sử cũ chỉ đọc, không ghi lại | 50,58 s; 193,18 s | 0 s | `tests/e2e_redo.py` 27/27 (trước sửa: 25 mục không đạt) | 0be86667 |
| ESL 5 · U6 · 6.5 | R03, R04 | Mã `e5u06s2k01`, `e5u06s2k02` trùng bài 6.2 | `e5u06s5k01v2`, `e5u06s5k02v2` | 40,52 s; 181,28 s | 0 s | như trên | 0be86667 |
| ESL 2 · U2 · 2.2 Jobs | L34 | Bài về nghề phát phim về quần áo và hỏi về áo khoác, bưu thiếp | Bài tranh riêng: “She is a firefighter. She works at a fire station. She uses a hose.”; hai câu “Where does she work?”, “What does she use?”; phim cũ giữ làm “Extra film”, không tính vào tiến độ; người đã học xong vẫn là đã xong | – | 0 s | `tests/e2e_esl_jobs.py` 18/18 | 8dd3e147 |

## 2. Bản thử không tiếng (mục 6), chờ duyệt giọng đọc

| Phim | Mã | Trước | Sau | Mốc | Phim sẽ đổi | Hình |
|---|---|---|---|---|---|---|
| Science 4 · U2 · 2.3 Energy changes | S04 | “Touch an old bulb, and it is hot!” | “Never touch a hot bulb.” | 107,72–110,60 s | 2,88 s (1,9%) | Bàn tay chỉ rời bóng đèn, ngọn lửa hiện cùng chữ “hot”; giữ câu “It makes light and some heat too.” |
| Science 4 · U6 · 6.3 Using conductors and insulators | S05 | “Cut a wire open.” | “Look at the diagram.” | 58,29–59,76 s | 1,47 s (0,9%) | Giữ nguyên sơ đồ lõi đồng, vỏ nhựa; chỉ đổi phụ đề và lời |
| Science 7 · U9 · 9.4 Has a reaction taken place? | S17a–c | Ba đoạn ra lệnh tự làm thí nghiệm | Đúng câu chữ trong lệnh | 138,67–168,41 s | 29,74 s (10,8%) | Giữ nguyên ba hình động; thêm nhãn “WATCH ONLY” cạnh tiêu đề; câu mới đặt đúng lúc hình đổi (146,8 · 155,7 · 167,0 s); giữ “That means oxygen.” và mốc k5 |

- Bản nháp do `tools/film_patch.py` tạo từ phim gốc: `python3 tools/film_patch.py <phim.mp4> S04|S05|S17 <ra.mp4>`; mỗi bản có 10 s phim gốc trước và sau. Tệp nháp gửi riêng cho thầy Nghĩa, không để trong kho mã công khai.
- Đo trên từng hình: ngoài đoạn thay không hình nào khác phim gốc; trong đoạn chỉ đổi thanh phụ đề, bàn tay và ngọn lửa (S04), nhãn “WATCH ONLY” (S17). Dòng chữ đỏ “DRAFT” chỉ có trong bản nháp.
- Giọng của phim Science 7 9.4 là **Alice** (ElevenLabs `Xb7hH8MSUJpSbSDYk0k2`), không phải Alex: dấu giọng cách các phim Alice khác 5–8, cách mọi giọng còn lại 33–61. Science 4 là Captain Shelly.

## 3. Cần quyết định trước khi thu giọng

1. Cho phép thu 5 đoạn trên và câu “She uses a hose.” của bài Jobs: 273 ký tự, xin trần 1.000 ký tự để có thể thu lại câu chưa đạt.
2. S17a theo lệnh bỏ mất “lighted splint”, trong khi câu k5 hỏi ghép “a lighted splint gives a squeaky pop”. Đề nghị: “Watch only. These tests are for trained teachers. A lighted splint gives a squeaky pop: that means hydrogen.”
3. Câu 122,65 s (“Now mix two clear solutions…”): thay thêm thì tổng là 33,6 s, vượt mức 30 s nên tách ra chờ duyệt.
4. T02: “ABO/Rh type” chưa được dạy trong bài; dễ hiểu hơn: “Which blood group is called the universal red cell donor?”. Hai cách viết đúng “group O negative”, “blood group O negative” vẫn bị chấm sai vì lệnh giữ đúng 6 cách viết.
5. Jobs (L34) cần duyệt riêng trước khi tính hoàn thành: trong nhánh thử, bài tranh được tính là đã học khi trẻ làm xong hai câu hỏi; mục tiêu của bài vẫn cần làm hết Practice.
6. S35a–b chưa sửa: phim, bài đọc và các câu r07, p18, n11, a05 của Science 8 2.3 vẫn nói máu O âm an toàn cho mọi người.

## 4. Tìm thấy thêm khi quét phụ đề (chưa sửa, không có trong danh sách 212 dòng)

- Science 6 · 2.2, 40,98–44,18 s: “Hold one end of a metal rod in a flame.” Cùng loại với S04. Gợi ý: “Picture a metal rod with one end in a flame.”
- Lời hướng dẫn thí nghiệm nên có câu “chỉ xem / giáo viên làm mẫu”: Science 7 · 8.1 (173,60 s, que đóm cháy gần hydrogen), Science 7 · 6.2 (194,29 s, đèn Bunsen), Science 9 · 1.1 (219,06 s, ethanol), Science 9 · 7.2 (108,24 s, axit sulfuric).
- `tests/science_safety.test.mjs` nay đọc 58.800 dòng lời phim của Stage 1–6 và báo lỗi nếu có thêm câu ra lệnh chạm, cắt, cầm lửa, điện.

## 5. Phép thử chung trên nhánh này (24/12, 19:33–19:43)

`e2e_transcript` 28/28 · `e2e_redo` 27/27 · `stop_answers` đạt · `e2e_esl_jobs` 18/18 (máy tính và điện thoại) · `e2e_sci_video` cho Science 8 2.3 và 9.2: 142/142 · `e2e_mobile` 136/136 · `e2e_family` 84/84 · 14 bài thử nội dung bằng node đạt. Trang thử chạy đúng tệp của nhánh (so dấu 12 tệp). Chưa xem trang thử bằng trình duyệt thật trên máy của thầy vì máy đang tắt.

## 6. Trước khi nhập vào staging

- Triển khai lại hàm `api` của staging (nội dung mới của ESL 2 2.2 và quy tắc “đã học xong thì vẫn là xong”). Trước đó, Unit 2 Test của ESL 2 trên trang thử vẫn đòi hai câu của phim cũ.
- Mới đọc phần viết và 21 lệnh ưu tiên của bản kiểm định; các dòng còn lại trong 212 dòng chưa xử lý (T04, E00–E02, S20, S21, S35, 10 đoạn Grammar ESL 2, 62 phim mang số cũ …).
