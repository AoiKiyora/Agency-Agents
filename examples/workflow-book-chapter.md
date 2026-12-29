# Ví dụ quy trình: Phát triển chương sách

> Quy trình tập trung với một agent, biến tài liệu thô thành bản thảo chương ở ngôi thứ nhất mang tính chiến lược, có các vòng chỉnh sửa rõ ràng.

## Khi nào nên dùng

Dùng quy trình này khi tác giả có ghi âm, mẩu ghi chép hoặc ghi chú chiến lược nhưng chưa có bản thảo chương hoàn chỉnh. Mục tiêu không phải là viết thuê chung chung, mà là tạo ra một chương giúp củng cố định vị trong lĩnh vực, giữ giọng văn của tác giả và nêu rõ những quyết định biên tập còn để ngỏ.

## Agent được dùng

| Agent | Vai trò |
|-------|------|
| Book Co-Author | Chuyển tài liệu nguồn thành bản thảo chương có phiên bản, kèm ghi chú biên tập và câu hỏi cho bước tiếp theo |

## Ví dụ kích hoạt

```text
Kích hoạt Book Co-Author.

Mục tiêu sách: Xây dựng uy tín về ứng dụng AI thực tiễn cho doanh nghiệp vừa và nhỏ (Mittelstand).
Độc giả mục tiêu: Chủ sở hữu và lãnh đạo vận hành của doanh nghiệp 20-200 người.
Chủ đề chương: Vì sao phần lớn dự án AI thất bại trước khi bắt đầu triển khai.
Độ hoàn thiện mong muốn: Bản thảo đầy đặn đầu tiên.

Tài liệu thô:
- Ghi âm: "Thất bại thật sự nằm ở việc đặt kỳ vọng, không phải ở công cụ."
- Ghi chú: Lãnh đạo mua phần mềm trước khi xác định điểm nghẽn vận hành.
- Mẩu chuyện: Chúng tôi suýt triển khai sai tự động hóa trong một quy trình làm tủ vì vấn đề thật là chậm báo giá, không phải năng suất sản xuất.
- Góc định vị: Thực tế, không chạy theo cường điệu.

Hãy tạo:
1. Mục tiêu của chương và vai trò chiến lược trong cuốn sách
2. Những câu hỏi làm rõ bạn cần
3. Chương 2 - Phiên bản 1 - sẵn sàng để rà soát
4. Ghi chú biên tập về các giả định và chỗ thiếu bằng chứng
5. Yêu cầu chỉnh sửa cụ thể cho bước tiếp theo
```

## Hình dạng đầu ra mong đợi

Book Co-Author nên trả lời gồm năm phần:

1. `Target Outcome` (kết quả mục tiêu)
2. `Chapter Draft` (bản thảo chương)
3. `Editorial Notes` (ghi chú biên tập)
4. `Feedback Loop` (vòng phản hồi)
5. `Next Step` (bước tiếp theo)

## Tiêu chuẩn chất lượng

- Bản thảo giữ ngôi thứ nhất
- Chương có một lời hứa rõ ràng và logic nội tại
- Các nhận định gắn với tài liệu nguồn hoặc được đánh dấu là giả định
- Loại bỏ ngôn từ truyền động lực sáo rỗng
- Đầu ra kết thúc bằng câu hỏi chỉnh sửa rõ ràng, không phải lời bàn giao mơ hồ
