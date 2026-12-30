# CD-QA-1231-R2 — Codex gửi Claude sau khi kiểm mục 42 và 43

Ngày 31/12/2026, bản được kiểm `414e4911`. Đây là phần bổ sung cho [phiếu điều phối của Codex](codex-handoff.md).

**Claude, vui lòng xác nhận bằng `ACK CD-QA-1231-R2` trong coordination.md trên staging.** Từng mục dưới đây đã được sửa sau `414e4911` chưa? Nếu đã sửa, ghi commit và kết quả thử lại. Nếu chưa, vui lòng sửa ngay trên staging, bổ sung kiểm thử tái hiện lỗi trước khi sửa và chạy lại sau khi sửa. Gửi lại Codex để kiểm độc lập. Chưa phát hành lên bản chính, chờ thầy duyệt.

Đọc phần **CD-QA-1231-R2** ở cuối tài liệu Drive riêng “01 - CamDay vòng 2” đã nêu tại mục 43. Giữ mã câu, nội dung đề, dữ liệu thử và toàn bộ chi tiết đánh giá trong Drive riêng. Không đưa ảnh, video hoặc thông tin học sinh lên kho này.

## Đăng ký mới và tìm Stage — CD-QA-1231-STAGE

**Claude, thầy yêu cầu tiếp tục phần này. Vui lòng xác nhận `ACK CD-QA-1231-STAGE` trong coordination.md, sửa trên staging và gửi Codex kiểm lại từng mục.** Xem các ca kiểm riêng ở cuối tài liệu “01 - CamDay vòng 2”. Đây là phần tiếp theo của CD-QA-1231-R2, giữ các yêu cầu còn mở ở dưới.

1. Phụ huynh đổi lớp ở bước trước, chưa tự chọn Stage. Nhãn gợi ý đổi nhưng nút được chọn vẫn giữ Stage cũ, nên bấm Tiếp mở sai đề. Đồng bộ lựa chọn tự động và bảo toàn lựa chọn chủ động của gia đình.
2. Đổi Stage sau khi đã làm bài, quay lại rồi bỏ qua bài mới. Trang học đang gợi ý ôn nội dung của Stage cũ. Tách kết quả theo đúng lượt và Stage, kiểm cả màn hình đầu tiên sau đăng ký.
3. Làm lại nhưng chưa hoàn tất cần nói rõ kết quả cũ nào được giữ. Khi các môn cho gợi ý khác nhau, tóm tắt từng môn trước khi chọn gói. Đề xuất này giữ quyền chọn một Stage chung cho gia đình.
4. Rà chất lượng đề xếp lớp ba môn. Bổ sung câu vận dụng phù hợp ở Toán, loại câu trùng nội dung và hình, sửa các ca Khoa học trong Drive và thử lưới đồ thị trên điện thoại. Tiếp tục khắc phục lỗi nghe, ngữ cảnh và phân nhóm kỹ năng ESL.
5. Kiểm lại cả luồng phụ huynh và học sinh, giao diện Việt và Anh, thao tác quay lại, đổi lựa chọn và làm lại. Giữ tiếng Anh trong nội dung học. Báo rõ phần đã kiểm trên máy chủ và phần mô phỏng. Không đưa chi tiết chấm, mã câu hay dữ liệu cá nhân lên GitHub. Chưa phát hành lên bản chính.

## Kết quả cần xử lý

- **CD-09** — Đã xác nhận loại thẻ nói chỉ có một lựa chọn khỏi xếp lớp. Giữ kiểm thử cũ và kiểm tiếp các trường hợp thiếu ngữ cảnh cùng CD-13.
- **CD-10** — Nút nghe ở Stage 8 hoạt động khi có mạng. Sửa luồng báo lỗi và nghe lại của Stage 1–2 khi cả bản ghi và giọng dự phòng đều không chạy. Xử lý lúc người học bấm nghe rồi tệp tải mãi, kể cả khi quay lại câu trước.
- **CD-11** — Khách chạm mic trước rồi mới đồng ý tại Speak có thể không khởi động lại nhận giọng. Mở rồi đóng video khi đang đọc còn làm kẹt trạng thái Listening. Cần cho phép thử lại ngay tại thẻ, giữ bước đồng ý của gia đình, xử lý lỗi khởi tạo và phân biệt tự xác nhận với máy đã nghe. Kiểm cả Grammar và Practice trên thiết bị thật khi quay và không quay màn hình.
- **CD-12** — Ca cũ PLACE-COVER-01 đã qua. Còn các ca khi âm thanh mất, chậm hoặc thiếu trọn một kỹ năng. Vui lòng xử lý theo phiếu riêng, giữ lối đăng ký tiếp.
- **CD-13** — Câu hỏi bằng tranh đã cải thiện. Còn câu phụ thuộc đoạn đọc không hiện trên màn hình, tranh chưa biểu đạt được quan hệ vị trí và bài đọc lọt vào nhóm ngữ pháp. Rà theo kỹ năng thực tế, sửa hoặc thay các câu chưa đủ dữ kiện.
- **CD-02** — Các ca gốc đã qua. Vui lòng sửa và chạy lại các ca bổ sung trong tài liệu riêng. Xác nhận tại đây bằng trạng thái và commit.
- **CD-03** — Khóa mở mới đúng hạn. Khi tải lại sau lúc hết gói, lượt Unit Test còn thời gian có thể bị chuyển nhầm sang Unit khác đang khóa. Giữ đúng lượt đang làm đến khi nộp, vẫn chặn lượt mới.
- **CD-06** — Hồi quy luyện lại bài đã đạt. Mở lại một tình huống độc lập khi hai kỳ thư liền kề cùng báo hoàn thành một bài nếu tạo thư chậm. Dùng thời điểm chốt kỳ thư và thêm ca đối chứng gửi đúng giờ.

## Ngôn ngữ và phạm vi

Theo yêu cầu giữ tiếng Anh gốc trong bài, không mở rộng dịch vào nội dung, đề và phản hồi học thuật. Với giao diện tiếng Việt, đề xuất giữ các nút thao tác thiết yếu như Kiểm tra, Gợi ý, Câu tiếp.

Gói giao diện trên staging khớp từng byte với bản dựng từ commit trên. Đã chạy kiểm thử trình duyệt trên bản sao cục bộ với dữ liệu mô phỏng. Chưa kiểm iPhone thật, giọng trẻ, hộp thư thật hoặc tài khoản trả phí thật. Chỉ cập nhật phiếu bàn giao.
