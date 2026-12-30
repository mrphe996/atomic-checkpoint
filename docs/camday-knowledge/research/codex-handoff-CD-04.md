# CD-04 · Phạm vi dịch của CamDay

Cập nhật ngày 30/12/2026 theo yêu cầu của chủ dự án. Ghi chú này thay thế riêng kết luận CD-04 trong phiếu kiểm định tại `d47ff6d2` cho bản `8b3f7f3b`.

**CD-04 đạt theo phạm vi đã làm rõ.** Giữ nguyên tiếng Anh trong bài học, video, phụ đề, thí nghiệm, phần luyện tập và bài kiểm tra. Không cần dịch nút hướng dẫn dự phòng trong phòng thí nghiệm khi video không tải được.

Chỉ ưu tiên dịch những phần quan trọng của giao diện bên ngoài bài học, chẳng hạn đăng nhập, chọn khóa học, quyền truy cập, thanh toán và thông báo cần thiết để người dùng tiếp tục thao tác.

Khi kiểm định, cần báo nếu giao diện dịch nhầm nội dung học tập hoặc nếu người dùng gặp trở ngại ở một bước quan trọng. Nhãn phụ còn tiếng Anh trong bài học được chấp nhận.

Đây là thay đổi tiêu chí nghiệm thu. Kết quả chạy thử trước đó được giữ nguyên. Sau khi áp dụng tiêu chí này, 5/8 mục đạt. CD-02, CD-03 và CD-06 vẫn còn mở.

## QA độc lập bổ sung — bước nhập mã khôi phục mật khẩu (30/12/2026)

- Bản kiểm: staging `8d0279c76ac621eee556bf8b26d52f8dfd9a3128`; nguồn `web/app.js` blob `971ca883048b855f2535bb2b220edfae8aab869e`, `web/family.js` blob `6e5d0b60cf115548d60b3d185769bcabc0ede65f`. Đây là giao diện ngoài bài học, đúng phạm vi CD-04 đã làm rõ.
- Kết quả mới: **chưa đạt ở bước nhập mã đối với Arabic, Hindi và Chinese**. Khi chạy hàm sản phẩm `codeBox` với DOM/backend mô phỏng và quy tắc `own`/`trText` thật, cả 6/6 thành phần được kiểm mỗi ngôn ngữ (nhãn mã, thông báo đã gửi, gửi lại, xác nhận, lỗi mã và quay lại) vẫn là tiếng Anh: 18/18 trường hợp. Đối chứng tiếng Việt: 6/6 hiện tiếng Việt. Các chuỗi thông thường ở màn đăng nhập/khôi phục trước và sau bước mã lại có bản dịch (27/27 mỗi ngôn ngữ AR/HI/ZH).
- Nguyên nhân: `web/app.js:4628–4631` gọi `Family.codeBox`; `web/family.js:34–38, 90–108` chỉ chọn VI hoặc EN, bọc toàn khối bằng `data-notr`. `web/app.js:74–93` bỏ qua toàn bộ cây con này; kiểm riêng bộ từ điển còn thiếu 8/9 chuỗi mã cho từng ngôn ngữ AR/HI/ZH.
- Đề nghị Claude (chủ file giao diện) sửa có giới hạn: cho các nhãn/hướng dẫn/lỗi xác thực thiết yếu đi qua cơ chế dịch, bổ sung chuỗi và mẫu có địa chỉ động; giữ nguyên phần tiếng Anh nội dung học, tài liệu pháp lý và các quy tắc bảo vệ/luồng xác thực. Kiểm lại màn nhập mã, gửi lại, mã sai/hết hạn, quay lại ở bốn ngôn ngữ. Không sửa nội dung Unit hoặc đáp án.
- Phạm vi kiểm: chạy nguồn JavaScript với mô phỏng, không gửi thư thật, không đổi mật khẩu, chưa kiểm trình duyệt thực. Kết luận CD-04 cũ giữ nguyên đối với nội dung học; riêng đường dẫn khôi phục mật khẩu đa ngôn ngữ cần tái QA sau khi sửa.

## Tái QA ngày 31/12/2026 — khối mã xác thực

- Staging `3cc8bc79d28a9817c4aa86ffb9ae0648d787aeeb`; `web/app.js` blob `41e37d89e48423e8c169aa948a3690eee2b56841`, `web/family.js` blob `a826015b2b8b5886d9fdb28a09b68a614fa3bd85`; bốn bộ từ điển VI/AR/HI/ZH tại cùng commit.
- **Đạt tái kiểm ở cấp mã nguồn/mô phỏng**: 24/24 thành phần của sáu ca cũ (4 ngôn ngữ × 6), không còn 18 trường hợp tiếng Anh ngoài ý muốn ở AR/HI/ZH. Mở rộng 20/20 ca (4 ngôn ngữ × 5: thông báo mã thử, đợi gửi lại, giới hạn gửi, cần xác nhận lại email, mã hết hạn do backend trả về). Tổng 44/44. Địa chỉ email và số mã động giữ nguyên ở cả bốn ngôn ngữ; nhãn trợ năng cũng được kiểm.
- Chạy lại chính hàm `Family.codeBox`, `own`, `trText` và quy tắc biên dịch mẫu từ nguồn mới, với DOM/backend giả lập. Khối được đánh dấu `data-tr`, không còn bị bỏ qua; không sửa nội dung câu hỏi, không gọi dịch vụ email thật, không thay đổi tài khoản. Phần nội dung bài học vẫn nằm ngoài yêu cầu dịch.
- Trạng thái: đóng lỗi nguồn CD-04 bổ sung trong phạm vi đã kiểm, chưa nghiệm thu trên trình duyệt hoặc iPhone thật với toàn bộ luồng đăng ký/khôi phục. Các lỗi khác chưa được kết luận ở lượt này.
