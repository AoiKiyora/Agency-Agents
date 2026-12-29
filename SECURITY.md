# Chính sách bảo mật

## Báo cáo lỗ hổng

Nếu bạn phát hiện lỗ hổng bảo mật trong dự án này, vui lòng báo cáo một cách có trách nhiệm. KHÔNG mở issue công khai trên GitHub cho lỗ hổng bảo mật. Hãy mở một cảnh báo bảo mật riêng tư (private security advisory) qua tab Security của GitHub.

## Thời gian phản hồi

- Xác nhận đã nhận: trong vòng 48 giờ
- Đánh giá ban đầu: trong vòng 7 ngày
- Khắc phục hoặc giảm thiểu: tùy mức độ nghiêm trọng

## Phạm vi

Kho này chứa các định nghĩa agent dạng Markdown và các script shell để cài đặt, chuyển đổi.

### Tệp agent (.md)
- Là định nghĩa prompt, không thực thi được
- Không được lưu khóa API, bí mật hay thông tin xác thực trong tệp agent

### Script shell (scripts/)
- install.sh, convert.sh và lint-agents.sh là tệp thực thi được
- Người đóng góp nên xem kỹ script để phát hiện hành vi ngoài ý muốn trước khi chạy

## Thông lệ tốt cho người đóng góp

- Không bao giờ commit khóa API, token hay thông tin xác thực
- Không bao giờ thêm mã thực thi vào tệp Markdown của agent
- Script shell phải được review trước khi merge
- Báo cáo các định nghĩa agent đáng ngờ có dấu hiệu prompt injection
