# Quy trình đa agent: Startup MVP

> Ví dụ từng bước về cách phối hợp nhiều agent để đi từ ý tưởng đến MVP được phát hành.

## Kịch bản

Bạn đang xây một MVP SaaS: công cụ họp nhìn lại (retrospective) cho đội làm việc từ xa. Bạn có 4 tuần để ra mắt sản phẩm chạy được, có đăng ký người dùng, một tính năng cốt lõi và landing page.

## Đội agent

| Agent | Vai trò trong quy trình này |
|-------|---------------------|
| Sprint Prioritizer | Chia dự án thành các sprint theo tuần |
| UX Researcher | Kiểm chứng ý tưởng bằng phỏng vấn nhanh người dùng |
| Backend Architect | Thiết kế API và mô hình dữ liệu |
| Frontend Developer | Xây dựng ứng dụng React |
| Rapid Prototyper | Đưa phiên bản đầu tiên chạy được thật nhanh |
| Growth Hacker | Lập chiến lược ra mắt trong lúc xây dựng |
| Reality Checker | Kiểm soát từng cột mốc trước khi đi tiếp |

## Quy trình

### Tuần 1: Khám phá + kiến trúc

**Bước 1 — Kích hoạt Sprint Prioritizer**

```
Kích hoạt Sprint Prioritizer.

Dự án: RetroBoard, công cụ retrospective thời gian thực cho đội làm việc từ xa.
Thời hạn: 4 tuần đến khi ra mắt MVP.
Tính năng cốt lõi: đăng nhập, tạo bảng retro, thêm thẻ, bỏ phiếu, việc cần làm.
Ràng buộc: một lập trình viên, dùng React + Node.js, triển khai lên Vercel + Railway.

Hãy chia thành 4 sprint theo tuần với sản phẩm bàn giao và tiêu chí nghiệm thu rõ ràng.
```

**Bước 2 — Kích hoạt UX Researcher (song song)**

```
Kích hoạt UX Researcher.

Tôi đang xây công cụ retrospective cho đội làm việc từ xa (5-20 người).
Đối thủ: EasyRetro, Retrium, Parabol.

Hãy phân tích nhanh đối thủ và xác định:
1. Những tính năng nào là bắt buộc phải có
2. Đối thủ còn yếu ở đâu
3. Một điểm khác biệt chúng ta có thể làm chủ

Xuất một bản tóm tắt nghiên cứu dài 1 trang.
```

**Bước 3 — Bàn giao cho Backend Architect**

```
Kích hoạt Backend Architect.

Đây là kế hoạch sprint: [dán đầu ra của Sprint Prioritizer]
Đây là bản tóm tắt nghiên cứu: [dán đầu ra của UX Researcher]

Thiết kế API và schema cơ sở dữ liệu cho RetroBoard.
Công nghệ: Node.js, Express, PostgreSQL, Socket.io cho thời gian thực.

Bàn giao:
1. Schema cơ sở dữ liệu (SQL)
2. Danh sách endpoint REST API
3. Sự kiện WebSocket cho cập nhật bảng theo thời gian thực
4. Đề xuất chiến lược xác thực
```

### Tuần 2: Xây tính năng cốt lõi

**Bước 4 — Kích hoạt Frontend Developer + Rapid Prototyper**

```
Kích hoạt Frontend Developer.

Đây là đặc tả API: [dán đầu ra của Backend Architect]

Xây dựng ứng dụng React RetroBoard:
- Công nghệ: React, TypeScript, Tailwind, Socket.io-client
- Trang: Login, Dashboard, Board view
- Component: RetroCard, VoteButton, ActionItem, BoardColumn

Bắt đầu với Board view, vì đó là trải nghiệm cốt lõi.
Tập trung vào thời gian thực: khi một người thêm thẻ, mọi người đều thấy.
```

**Bước 5 — Kiểm chứng thực tế ở giữa chặng**

```
Kích hoạt Reality Checker.

Chúng tôi đang ở tuần 2 trong 4 tuần xây MVP RetroBoard.

Những gì đã có đến nay:
- Schema cơ sở dữ liệu: [dán]
- Endpoint API: [dán]
- Component frontend: [dán]

Đánh giá:
1. Có thực tế để phát hành trong 2 tuần nữa không?
2. Nên cắt gì để kịp hạn?
3. Có nợ kỹ thuật nào sẽ gây họa khi ra mắt không?
```

### Tuần 3: Hoàn thiện + landing page

**Bước 6 — Frontend Developer tiếp tục, Growth Hacker bắt đầu**

```
Kích hoạt Growth Hacker.

Sản phẩm: RetroBoard, công cụ retrospective cho đội nhóm, ra mắt sau 1 tuần.
Đối tượng: Quản lý kỹ thuật và scrum master ở công ty ưu tiên làm việc từ xa.
Ngân sách: 0 USD (chỉ ra mắt tự nhiên).

Hãy lập kế hoạch ra mắt:
1. Nội dung landing page (hero, tính năng, CTA)
2. Kênh ra mắt (Product Hunt, Reddit, Hacker News, Twitter)
3. Trình tự ra mắt theo từng ngày
4. Chỉ số cần theo dõi trong tuần 1
```

### Tuần 4: Ra mắt

**Bước 7 — Kiểm chứng thực tế lần cuối**

```
Kích hoạt Reality Checker.

RetroBoard đã sẵn sàng ra mắt. Hãy đánh giá mức sẵn sàng production:

- URL đang chạy: [url]
- Đã tạo tài khoản thử: có
- Theo dõi lỗi: đã cấu hình Sentry
- Sao lưu cơ sở dữ liệu: tự động hằng ngày

Hãy đi qua danh sách kiểm tra ra mắt và đưa ra quyết định GO / NO-GO.
Yêu cầu bằng chứng cho từng tiêu chí.
```

## Khuôn mẫu chính

1. **Bàn giao tuần tự**: Đầu ra của agent này trở thành đầu vào của agent tiếp theo
2. **Làm việc song song**: UX Researcher và Sprint Prioritizer có thể chạy cùng lúc trong tuần 1
3. **Cổng chất lượng**: Reality Checker ở giữa chặng và trước khi ra mắt giúp tránh phát hành mã hỏng
4. **Chuyển ngữ cảnh**: Luôn dán đầu ra của agent trước vào prompt kế tiếp, vì các agent không dùng chung bộ nhớ

## Mẹo

- Sao chép-dán đầu ra của agent giữa các bước; đừng tóm tắt, hãy dùng toàn bộ đầu ra
- Nếu Reality Checker nêu vấn đề, hãy quay lại chuyên gia liên quan để sửa
- Hãy nghĩ đến agent Orchestrator để tự động hóa luồng này khi bạn đã quen làm thủ công
