# Quy trình đa agent: Sprint làm landing page

> Ra mắt một landing page tối ưu chuyển đổi trong một ngày với 4 agent.

## Kịch bản

Bạn cần một landing page cho sản phẩm mới. Trang phải đẹp, chuyển đổi được khách truy cập và lên mạng trước khi hết ngày.

## Đội agent

| Agent | Vai trò trong quy trình này |
|-------|---------------------|
| Content Creator | Viết nội dung |
| UI Designer | Thiết kế bố cục và đặc tả component |
| Frontend Developer | Xây dựng trang |
| Growth Hacker | Tối ưu chuyển đổi |

## Quy trình

### Buổi sáng: Nội dung + thiết kế (song song)

**Bước 1a — Kích hoạt Content Creator**

```
Kích hoạt Content Creator.

Viết nội dung landing page cho "FlowSync", một nền tảng tích hợp API
kết nối hai công cụ SaaS bất kỳ trong chưa đầy 5 phút.

Đối tượng: lập trình viên và PM kỹ thuật ở công ty cỡ vừa.
Giọng điệu: tự tin, súc tích, hơi dí dỏm.

Các phần cần có:
1. Hero (tiêu đề + tiêu đề phụ + CTA)
2. Nêu vấn đề (3 nỗi đau)
3. Cách hoạt động (3 bước)
4. Bằng chứng xã hội (khung mẫu lời chứng thực)
5. Bảng giá (3 gói: Free, Pro, Enterprise)
6. CTA cuối trang

Giữ nội dung dễ lướt đọc. Không dài dòng.
```

**Bước 1b — Kích hoạt UI Designer (song song)**

```
Kích hoạt UI Designer.

Viết đặc tả thiết kế cho landing page SaaS. Sản phẩm: FlowSync (nền tảng tích hợp API).
Phong cách: gọn gàng, hiện đại, có tùy chọn chế độ tối. Hướng thẩm mỹ như Linear hoặc Vercel.

Bàn giao:
1. Wireframe bố cục (thứ tự các phần + khoảng cách)
2. Bảng màu (chính, phụ, nhấn, nền)
3. Kiểu chữ (cặp font, cỡ tiêu đề, cỡ nội dung)
4. Đặc tả component: phần hero, thẻ tính năng, bảng giá, nút CTA
5. Điểm ngắt responsive (di động, máy tính bảng, desktop)
```

### Buổi trưa: Xây dựng

**Bước 2 — Kích hoạt Frontend Developer**

```
Kích hoạt Frontend Developer.

Xây dựng landing page từ các đặc tả sau:

Nội dung: [dán đầu ra của Content Creator]
Thiết kế: [dán đầu ra của UI Designer]

Công nghệ: HTML, Tailwind CSS, JS thuần tối thiểu (không cần framework).
Yêu cầu:
- Responsive (ưu tiên di động)
- Nhanh (không có tài nguyên nặng, dùng font hệ thống cũng được)
- Dễ tiếp cận (tiêu đề đúng cấp, alt text, trạng thái focus)
- Có form đăng ký email hoạt động được (action URL: /api/subscribe)

Bàn giao một tệp index.html duy nhất sẵn sàng triển khai.
```

### Buổi chiều: Tối ưu

**Bước 3 — Kích hoạt Growth Hacker**

```
Kích hoạt Growth Hacker.

Đánh giá landing page này về tối ưu chuyển đổi:

[dán HTML hoặc mô tả trang hiện tại]

Đánh giá:
1. CTA có nằm trong màn hình đầu tiên không?
2. Đề xuất giá trị có rõ trong dưới 5 giây không?
3. Luồng đăng ký có điểm vướng nào không?
4. Bạn sẽ chạy những thử nghiệm A/B nào trước?
5. SEO cơ bản: thẻ meta, thẻ OG, dữ liệu có cấu trúc

Hãy đưa ra thay đổi cụ thể, không phải lời khuyên chung chung.
```

## Dòng thời gian

| Giờ | Hoạt động | Agent |
|------|----------|-------|
| 9:00 | Bắt đầu nội dung + thiết kế (song song) | Content Creator + UI Designer |
| 11:00 | Bắt đầu xây dựng | Frontend Developer |
| 14:00 | Phiên bản đầu tiên sẵn sàng | — |
| 14:30 | Đánh giá chuyển đổi | Growth Hacker |
| 15:30 | Áp dụng góp ý | Frontend Developer |
| 16:30 | Phát hành | Triển khai lên Vercel/Netlify |

## Khuôn mẫu chính

1. **Khởi động song song**: Nội dung và thiết kế diễn ra cùng lúc vì chúng độc lập với nhau
2. **Điểm hợp nhất**: Frontend Developer cần cả hai đầu ra trước khi bắt đầu
3. **Vòng phản hồi**: Growth Hacker đánh giá, sau đó Frontend Developer áp dụng thay đổi
4. **Giới hạn thời gian**: Mỗi bước có khung giờ rõ ràng để tránh phình phạm vi
