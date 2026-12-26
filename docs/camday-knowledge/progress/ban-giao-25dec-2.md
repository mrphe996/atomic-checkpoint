# Bàn giao 25/12/2026, đợt 2 (nhánh `codex-fix-24dec`)

Theo “CamDay · Lệnh sửa đợt 2 cho Claude”. Mốc “trước” là `ea78359d`. **Chưa nhập staging, không đổi bản chính, không thu giọng, không đưa phim lên kho, không đụng dữ liệu người học.** Tệp này nằm trong kho mã công khai nên không ghi đáp án của Unit Test.

- Trang thử: https://atomic-checkpoint-git-codex-fix-24dec-mrphe996s-projects.vercel.app, máy chủ chấm riêng `api-trial`. Mã của trang: `35360783` (commit sau đó chỉ là tài liệu). `api-trial` bản 3 dùng mã chung của `8168cb47`, tự chấm lại 762 đề bằng khoá của chính nó: 0 đề thiếu điểm. Bốn tệp trên trang (`app.js`, `core.js`, `grade-core.js`, Science 8 Unit 9) đã so từng ký tự với nhánh: giống hệt. Danh mục phim mở: 58 phim cho khách, 124 cho tài khoản miễn phí.
- Cách kiểm: **TĐ** = trình duyệt tự động trên máy làm việc, người học mô phỏng, phim giả đúng độ dài; **MÃ** = phép thử chạy thẳng trên mã và dữ liệu; **THẬT** = trang thử đang chạy, gọi qua mạng. Chưa có điện thoại thật, tài khoản học sinh thật hay học sinh thật trong đợt này.
- Hai người sửa làm song song ở hai nhánh riêng. Sau khi ghép, một người thứ ba không tham gia sửa đã kiểm ba lượt, mỗi lượt xem đúng chỗ vừa sửa: 12 lỗi, 8 lỗi, rồi 4 lỗi nhỏ (mục 3).

## 1. Mã đã đóng trên bản thử

| Mã | Trước (`ea78359d`) | Sau | Phép thử | Commit |
|---|---|---|---|---|
| L31 · nút học thử | 307 Unit đều có nút Preview, 253 nút dẫn tới bài khoá | Nút “Preview” chỉ ở 54 Unit khách được xem. 253 Unit còn lại mở danh sách bài và ghi rõ cần tài khoản và gói. Nút và cổng phim đọc cùng một dòng (`PREVIEW` trong `web/core.js`) | `test_media.mjs` so trang với cổng ở 307 Unit; `Kiem-tra-preview.mjs` 54/253, 0 lệch; `e2e_landing` 18/18; TĐ, MÃ | fdd78ce3 |
| L31 · phim chưa về | Không có lối ra khi chờ; lỗi nào cũng báo do Internet; nút đổi sang Pause khi chưa có hình | Quá 12 giây có “Try again” và đường về danh sách bài. Tách lỗi: cần đăng nhập, chưa có khoá, lỗi phía Camday, đường truyền. Chỉ báo đang phát khi hình chạy. Rời bài hoặc bấm lại thì yêu cầu cũ bị huỷ; liên kết hết hạn giữa chừng được xin lại và phim tự chạy tiếp từ chỗ đó, cả khi người học vừa tua sang chỗ khác; mở lại một câu đã xong đúng lúc phim vừa chạy tiếp thì câu không tự đóng nữa; tài khoản mở ở máy khác thì trang đăng nhập nói rõ lý do | `e2e_film_load` 26/26 (bản cũ trượt); TĐ, thêm một máy chủ phim giả cho liên kết hết hạn thật | cb3bcb80, 0a3b1159, 15499e03, ad5838bc, d54c9e41, 35360783 |
| 7 lần tua phải bấm lại | Bấm vào thanh ở 47%, 67%, 74% không có tác dụng | Chỗ bấm trúng dấu của câu chưa mở. Nay đi tới câu kế tiếp như bấm cạnh dấu | `e2e_rewatch`; TĐ | 8188bf1f |
| T03, T04 | 98/118 ca | 118/118 ca, 40/40 ca cũ. Câu trả lời được đọc theo nghĩa: bể hay bóng nào, đại lượng nào, hơn hay kém, phủ định, nêu là sự việc hay nguyên nhân. Hai bóng chỉ được so, không cộng phần trăm. Số liệu mục 2 | `Science-qa.cjs`, `stop_answers.mjs` 1 638 câu và 98 thử thay chữ; MÃ | cec798d6, 7f667f33, 40df3da5, 3f4e76ac, 26f2a435, 17726594, 050d44fb, 31371b78, 2fa23eab, 8168cb47 |
| Bấm Check hai lần | Cùng lựa chọn sai bấm lần nữa vẫn mất lượt | Không mất lượt, cả ở bước chọn lý do, sau “Watch again”, sau tải lại và môn tiếng Anh. Bản ghi giữ câu gốc, lý do đã chọn, kết quả; mở lại thấy mình đã chọn lý do nào. Đánh dấu cùng các ô theo thứ tự khác, đặt lại nhãn về chỗ cũ cũng không mất lượt | `e2e_reason_step` 44/44; TĐ | 314d150b, 85b74fd9, dbab6e27, 050d44fb |
| 77 thí nghiệm | Trang đòi thí nghiệm, máy chủ không đòi | Một bộ điều kiện (`shared/test-rules.js`) cho trang, lúc bắt đầu, lúc nộp. Giữ quy tắc phải xong thí nghiệm. Người đã làm bài trước khi có thí nghiệm (12/12) không bị hỏi lại. Chưa đủ thì không ghi đồng hồ | `Kiem-tra-dieu-kien.mjs` 0/307 lệch; `unit-gate` 46/46: 78/78 Unit khớp ở hai trạng thái, cả bắt đầu và nộp; Science 7 Unit 3 (mở thử) không đòi thí nghiệm ở cả ba nơi; MÃ (cơ sở dữ liệu trong bộ nhớ) | 0825cddf |
| Trang Tests & exams | “Ready to take” hiện khi mới đủ câu Core; cả khi bài đang chờ chấm, còn câu phải ôn hoặc chưa có gói | Trang hỏi đúng quy tắc của trang Unit Test: ghi còn thiếu bài hay thí nghiệm nào, “Awaiting marking”, “Review first · 1 question”, “needs the full course”. Danh sách đề không tải được thì trang nói vậy và không ghi “Ready”. Chỉ còn thiếu thí nghiệm thì nút bước kế tiếp dẫn tới thí nghiệm | `e2e_tests_hub` 18/18, cả điện thoại; TĐ | f131b4cb, 15499e03, d54c9e41, 8168cb47 |
| L34 · XP | Người đã mở bài ở bản trung gian: 35 thành 55 | 35→35, 35→35, 45→45, 35→35, 0→40, 0→35. Câu còn mở trong bài đã xong là ôn, không có XP. Điểm đã nhận giữ nguyên | `e2e_esl_jobs` 35/35; TĐ, MÃ | 3b9ac108 |
| Nghĩa của XP ôn | Năm loại câu ôn vẫn ghi +12 XP; câu dừng ghi +12 nhưng cho 10 | Nhãn đúng bằng điểm được nhận; câu ôn không ghi điểm; Practice không hứa điểm cho câu mà Question Bank đã cho điểm; bảng “How XP works” nói rõ | `e2e_tests_hub` H7, H8; `e2e_redo` | f131b4cb, 176eb2c1 |
| R01–R04 · Redo | Câu sai rồi đúng lần hai mở ra ở trạng thái khoá | Lượt cũ giữ làm lịch sử, mở lượt mới. Vẫn phải đúng ngay mới ra khỏi danh sách | `e2e_redo` 83/83: bốn câu của lệnh, sai hai lần, tải lại giữa chừng, hai bài cùng mã, hai tab; TĐ | fc39f2fd |
| Xem lại đoạn | 3 430/5 254 câu quay về giây 0, có câu lùi hơn 8 phút | Quay về đoạn giảng, tới câu thì dừng, giữ chữ đã gõ. 443 câu sau phút 5: không câu nào về 0; 259 câu còn bắt đầu ở 0 đều là câu đầu tiên của phim. Đoạn dài nhất 119 s, giữa dãy 28 s. 882 câu được ghi lại đúng đoạn phim nói ra đáp án: mốc cũ của tiếng Anh Stage 1–5 trỏ sai ở 363/543 câu, người kiểm tìm thêm 103 câu. Đang xem lại mà bấm sang chỗ khác thì phim không nhảy về nữa. “From the start” là nút riêng | `study-core.test.mjs` hỏi mọi câu của mọi phim; `e2e_rewatch` 14/14, cả điện thoại; MÃ, TĐ | 8188bf1f, b8f27abe, 15499e03, d54c9e41 |
| Bảy câu tự chọn, nay là chín | Lời sau câu mở sẵn trong Transcript | Che tới khi trả lời hoặc bỏ qua, rồi mở tiếp. Không chặn, không điểm | `e2e_rewatch`, `e2e_transcript`; TĐ | 8188bf1f |
| 79 bài gọi số cũ | Transcript và phụ đề mang số bài cũ | Chữ và phụ đề mang số và tên bài hiện tại. Tên chương: 0/79 có số bài. Lời nói trong phim chưa đổi | `e2e_transcript`; TĐ | 8188bf1f |
| E103 · ESL 8 6.7 | Dữ kiện về Lan có ở 24,75 s, “Watch again” lại về 0 | Câu ở 53,78 s có nút xem lại đúng đoạn đó; Transcript có dòng “On the screen” | `e2e_core_stops`, `e2e_rewatch`; TĐ | 8188bf1f |
| L37 · ESL 2 4.5 | Hỏi cách viết âm dài i mà phim không dạy | Trước câu: xem tranh kite, night, fly, chữ i_e, igh, y tô màu, nghe rồi tự đọc. Câu ba dùng từ mới light. Chương thời tiết mang tên “Review: …” | `film-cards.test.mjs`, `e2e_core_stops` 25/25; TĐ | d8e7f85b |
| L39 · ESL 2 6.2 | Hỏi chân dế mà chưa thấy con dế | Xem dế, nói “A cricket is an insect.”, đếm sáu chân có đánh số trên cùng một tranh; rồi một côn trùng khác (bọ cánh cứng) | như L37 | d8e7f85b |
| L30, L40, L48, L54, L57 | Thiếu phần làm mẫu, câu hỏi trùng dữ kiện | L30: đọc nhiệt kế 20 °C trước rồi mới 25 °C. L40, L48: thêm một câu của bài với tranh mới. L54: hai manh mối trên tranh cũ, rồi tự đoán với một cánh cửa mới. L57: `but` = tương phản, thêm một câu mới, có phần giải thích ngắn đứng trước câu hỏi. Câu hỏi °C của L30 đứng sau nhiệt kế. Mặt đồng hồ đo: kim không còn che con số phải đọc | như L37; `e2e_film_cards` 598/598, cả điện thoại | d8e7f85b, c1ac57ac |

## 2. T03, T04 bằng số

Người kiểm độc lập viết ba bộ câu trả lời, kèm kết quả mong đợi, trước khi mở mã. **Bộ 3 là bộ duy nhất chưa hề dùng để sửa, nên là số gần với học sinh lạ nhất.**

| Bộ | Bản | Câu đúng: điểm ngay / hỏi thêm / mất lượt | Câu sai: được điểm / hỏi thêm / báo sai | Câu mơ hồ: được điểm / hỏi thêm / báo sai |
|---|---|---|---|---|
| **3** (60 câu, chưa dùng để sửa) | `ea78359d` | 0 / 17 / 9 | 0 / 15 / 5 | 0 / 2 / 12 |
| | nay | 4 / 22 / 0 | 0 / 12 / 8 | 0 / 14 / 0 |
| 2 (100 câu) | `ea78359d` | 0 / 26 / 18 | 0 / 18 / 14 | 0 / 8 / 16 |
| | nay | 29 / 15 / 0 | 0 / 22 / 10 | 0 / 24 / 0 |
| 1 (240 câu) | `ea78359d` | 17 / 79 / 18 | 0 / 53 / 33 | 3 / 14 / 23 |
| | nay | 104 / 10 / 0 | 0 / 47 / 39 | 0 / 40 / 0 |

- **Đọc thế nào:** không câu sai hay mơ hồ nào được điểm, không câu đúng nào mất lượt. Nhưng với cách nói lạ (bộ 3), chỉ 4/26 câu đúng được điểm ngay; 22 câu còn lại phải qua bước chọn lý do. Bước đó không trừ lượt của người trả lời đúng. Số cao ở bộ 1 và 2 là sau khi đã sửa theo chính hai bộ ấy.
- Đảo tên hai bể hoặc hai bóng trong 646 câu được điểm: 2 câu còn được điểm, cả hai do cách đảo của phép thử (một câu thành vô nghĩa, một câu thành đúng).
- Sau bước chọn lý do (`e2e_reason_step`, trên thẻ câu hỏi và trong phim): chọn đúng ngay thì đủ điểm; chọn sai thì mất một lượt và được giải thích, chọn lại đúng thì nửa điểm; thoát trước khi kiểm lý do thì không mất lượt và sửa được câu; mở lại thì thấy lý do đã chọn, bản ghi giữ cả câu gốc.
- Bể đúng nhưng lý do sai (“A because it is narrower”) đi qua bước chọn lý do. Chọn bể B thì báo sai ngay, không khen “Tank A is right”.
- Một cách đọc cần giáo viên môn biết: “In tank A the water is 1 m deeper in B, so A” được điểm, vì đọc như thiếu chữ “than” (bản trước báo sai). Nếu thầy cô muốn chặt hơn thì chuyển sang hỏi thêm.

## 3. Người kiểm độc lập

| Lượt | Tìm thấy | Đã xử lý |
|---|---|---|
| 1, sau khi ghép | 12 lỗi. Nặng nhất: hai lỗi đọc câu ở T03, T04 (câu không dấu phẩy, hai tên trong một hơi). Còn lại: đoạn xem lại không chứa đáp án; Tests & exams nói khác trang Unit Test; phim hết hạn liên kết; tua khi đang xem lại; đánh dấu cùng ô theo thứ tự khác vẫn mất lượt; Practice hứa điểm đã cho; thẻ hỏi trước khi phim nói; kim che số; con trỏ bàn phím; trang đăng nhập không nói lý do | 12 |
| 2 | 8 lỗi. Ba lỗi chấm: câu hỏi ngược (“isn't it A?”), câu tự sửa lời, “A. B is wider and has more pressure”. Còn lại: 103 đoạn xem lại thiếu đáp án; mất cú tua khi liên kết hết hạn; danh sách đề không tải được; nút bước kế tiếp; điểm giảm khi làm Practice kém hơn Question Bank | 7; điểm giảm chờ thầy Nghĩa (mục 5) |
| 3 | Chỗ sửa của lượt 2 đều đúng. 4 lỗi nhỏ: câu hỏi ngược mở đầu bằng một đại lượng; thẻ “Continue learning” khi đã xong mọi bài; tên thí nghiệm khi danh sách đề chưa về; hai bài tiếng Anh 9 phim không nói đáp án | 3; tiếng Anh 9 ở mục 5 |

Hai commit cuối người kiểm chưa đọc lại: `8168cb47` (ba lỗi nhỏ của lượt 3, người sửa kiểm bằng bộ phép thử của người kiểm) và `35360783` (một lỗi hiếm của trình phát, lộ ra khi chạy lại phép thử lúc máy đang nặng; nay có phép thử bắt được nó mỗi lần).

## 4. Phim (mục 3 của lệnh)

Trang thử vẫn phát 49 phim cũ. Phim đã sửa chưa vào kho nào; dữ liệu bài đi kèm nằm ở nhánh `films-24dec` (`afffb80c`), đã ghép theo từng trường với đợt này.

| Bài | Nhánh phim nói gì ở mốc cần nghe | Trang thử hiện nay |
|---|---|---|
| Science 4 2.3 | 107,72: “Never touch a hot bulb.” | Phim cũ; trên hình có dòng “Never touch a hot bulb!” |
| Science 4 6.3 | 58,29: “Look at the diagram.” | Phim cũ; dòng “Look at the drawing. Never cut a wire.” |
| Science 6 2.2 | 40,98: “One end of this metal rod is in a flame.” | Phim cũ; dòng “Only watch. Never hold metal in a flame.” |
| ESL 1 8.2 | 340,1–371,9: người đi bộ, kiểm tra xe đã dừng, đi cùng người lớn. Câu dừng 377,37 cùng ngữ cảnh | Phim cũ |
| Science 8 2.3 | 172,0–191,0: hồng cầu O âm trong cấp cứu, vẫn phải thử hoà hợp. **Cần giáo viên môn duyệt** | Phim cũ |
| Science 7 9.4 | 122,65: vẫn là “Now mix two clear solutions…”. Cần thu một câu | Dòng “Watch two clear solutions mix. Do not try this.” ở cả hai bản; thêm một dòng ở phần thử khí |
| Science 7 11.3 | 8%, 21%, 31% ở lời, phụ đề, câu hỏi, lời giải, bài đọc. Bộ chấm không chứa số nào của phim | 15%, 80%, 90% ở mọi chỗ |
| X6 · Science 8 Unit 4 | Chữ cuối giữ 2,87 s (trước 1,87 s). Thêm đúng 1 giây hình đứng yên, các khung khác giữ nguyên. Không hiện sớm hơn được: tới 40,5 s hình vẫn là ion natri, đủ 11 electron ở 40,53 s | Tệp cũ, chờ thầy Nghĩa đồng ý thay |
| X2 · Science 4 Unit 6 | Giữ bản mới | Đã đúng từ đợt trước |

Các dòng trên hình tự mất khi phim không còn nói câu cũ (`film_cards.py`, `said=`); `science_safety.test.mjs` bắt buộc mỗi câu nguy hiểm đang chờ thu giọng phải có một dòng như vậy (7e47dd2a).

**49 MP4 mới: chưa chấm theo thang 100.** Chưa có người xem và nghe đủ từng phim, nên không ghi điểm nào.

## 5. Chưa đóng

| Mã | Vì sao | Cần gì |
|---|---|---|
| L31 · 10 phim khách còn bị từ chối (ESL 2–5 bài 1.1; ESL 3–5, Math 1–2, Science 2 bài 3.1) và 54 phiên phát thật | Cổng phim mà trang thử đang hỏi chưa có mã mới. Mã đã sẵn sàng, đã thử với mọi bài, chưa được phép đưa lên | Thầy Nghĩa đồng ý cập nhật hàm `media`. Chi tiết gửi riêng |
| 49 phim đã sửa | Chưa được phép đưa vào kho | Thầy Nghĩa |
| Sáu phim Science vượt 30 giây hoặc 15% (7 11.3 và 13.1; 8 1.1 và 6.2; 9 5.1 và 13.1) | Vượt mức cho phép | Thầy Nghĩa |
| Science 7 9.4, lời nói của 79 phim gọi số cũ, ESL 2 2.1 và 8.2 còn nói “Atomic English” | Cần thu giọng | Thầy Nghĩa |
| T02 | Lệnh yêu cầu giáo viên duyệt định dạng trước | Giáo viên môn |
| U08, U10 | Đề công khai đúng (752, hình 15/60; d = 134°, e = y). `api-trial` tự chấm lại 762 đề bằng khoá của chính nó: 0 đề thiếu điểm. Trên mã chấm: số đúng được điểm; kết quả tính theo số cũ của U08 (viết dấu chấm hay dấu phẩy) và một số nhầm của U10 không được điểm. Chưa nộp thử bằng tài khoản thật | Một tài khoản thử được đăng nhập |
| Điểm khi làm Practice kém hơn Question Bank | Đúng ở Question Bank rồi sai hai lần ở Practice thì tổng điểm giảm tối đa 10. Có từ trước; đợt này không đổi vì sửa là cộng lại điểm cho tài khoản thật | Thầy Nghĩa |
| Khoảng 100 câu tiếng Anh Stage 6–9 (phần lớn Stage 7–9) hỏi về bài đọc mà phim không đọc đáp án thành tiếng; riêng ESL 9 bài 9.9 (k1, k7) và 4.9 (k6) phim kể chuyện khác với câu hỏi | Chưa xem được chữ có hiện trên hình hay không: máy này không có phim | Thầy Nghĩa: hiện đoạn văn trước câu hỏi, hay sửa câu hỏi |
| Ba vai trò trên trang thật, 10 ca lỗi trên điện thoại thật (nhất là iPhone khi liên kết phim hết hạn), trình đọc màn hình thật, học sinh thật | Chỉ có mô phỏng | Người thử |

Máy chủ đọc tiến độ học sinh đã lưu (bài đã xong, thí nghiệm đã xong); nó không tự xác minh lại việc xem phim hay làm thí nghiệm. Đợt này không đổi điểm đó.

## 6. Theo vai trò

- **Khách:** nút học thử đúng quyền, có lối ra khi phim không về. 10 phim nêu ở mục 5 vẫn chưa phát.
- **Người học:** chấm Science, bấm hai lần, xem lại đoạn, bảy bài tiếng Anh và Toán, Redo, XP, điều kiện vào Unit Test.
- **Người dạy:** không đổi giao diện. Class test vẫn tính như cũ. Bản ghi câu Science có thêm `typed` (câu gốc) và `why` (lý do đã chọn).

## 7. Đã đổi những gì

| Loại | Tệp |
|---|---|
| Dữ liệu bài | 141 tệp Unit. `lv.rev` (đoạn xem lại) ở 614 bài; câu dừng ở 7 bài; thẻ ở 7 bài; tên chương ở 2 bài; dòng trên hình ở 7 bài. Không đổi mã câu cũ |
| Giao diện | `web/app.js`, `core.js`, `qengine.js`, `figures2.js` (mặt đồng hồ đo), `backend.js`, `styles*.css` |
| Mã chung với máy chủ | `shared/grade-core.js`, `test-rules.js`, `study-core.js` và các bản sao |
| API | `submit-test.js` (điều kiện vào bài); `test-rules.js`, `grade-core.js` trong `_shared`; `api/index.ts` ghim mã chung ở `8168cb47` |
| Phim | Không tệp nào trên trang thử. Ở nhánh `films-24dec`: một tệp hướng dẫn thí nghiệm (X6) |

**Nhập staging:** trang, hàm `api` và gói khoá riêng (U08) phải lên cùng một lần. Bộ chấm cũ không đọc được bảng từ mới của hai câu Science.

**Khôi phục:** cả đợt: đưa nhánh về `ea78359d` và ghim `api-trial` về `a6bb68dd`. Từng nhóm: `git revert` commit ở mục 1; ba tệp `grade-core.js` và hai tệp `stage8-unit09`, `stage7-unit11` phải trả cùng nhau. Bản ghi người học không cần chuyển đổi: các trường mới được bỏ qua ở bản cũ.

## 8. Chạy lại

```
node tools/write-config.mjs && node tools/dev-server.mjs &
node "<QA>/Science-qa.cjs"; node "<QA>/Kiem-tra-preview.mjs"; node "<QA>/Kiem-tra-dieu-kien.mjs"
node tests/test_media.mjs; node tools/media-open.mjs --check; node tests/stop_answers.mjs; node tests/unit-gate.test.mjs
node --test tests/film-cards.test.mjs tests/study-core.test.mjs; node tests/science_safety.test.mjs
for t in landing film_load rewatch transcript core_stops film_cards reason_step tests_hub esl_jobs redo eut; do python3 tests/e2e_$t.py; done   # PHONE=1: điện thoại
```

Trượt từ trước, `ea78359d` cũng trượt: `align_maths_marker` 1/14 118 ca, `align_science_marker` 1/5 761 ca, `api.test` (thiếu tệp riêng), `e2e_primary` P3, `e2e_ui`, `e2e_maths_book` 97/98, `e2e_tutor` T10, `e2e_steps`, `e2e_progress` P2 (tìm tên đề cũ).

Đã chạy lại trên bản cuối (từ `8168cb47`; các phép thử trình phát chạy lại sau `35360783`), trình duyệt tự động, không ca nào trượt. Số trong ngoặc là cỡ điện thoại: `landing` 18, `guest_topic` 6, `purchase` 17, `film_load` 26 (26), `rewatch` 14 (14), `core_stops` 25 (25), `film_cards` 598 (598), `tests_hub` 18 (18), `reason_step` 44, `transcript` 31 [1 240 phim, 5 254 câu], `sci_video` 212, `mobile` 136, `esl_grammar` 72, `redo` 83, `sync` 25, `esl_jobs` 35, `eut` 12, `ut_print` 13, `para` 12, `listen_play` 6, `esl_s1_tap` 17, `device` 8, `vgate` 8.
