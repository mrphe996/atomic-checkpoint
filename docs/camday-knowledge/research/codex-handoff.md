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