# Quy trình đa agent: Startup MVP với bộ nhớ bền vững

> Vẫn là quy trình startup MVP trong [workflow-startup-mvp.md](workflow-startup-mvp.md), nhưng có máy chủ bộ nhớ MCP quản lý trạng thái giữa các agent. Không còn bàn giao bằng sao chép-dán.

## Vấn đề của bàn giao thủ công

Trong quy trình tiêu chuẩn, mỗi lần chuyển giữa các agent trông như thế này:

```
Kích hoạt Backend Architect.

Đây là kế hoạch sprint: [dán đầu ra của Sprint Prioritizer]
Đây là bản tóm tắt nghiên cứu: [dán đầu ra của UX Researcher]

Thiết kế API và schema cơ sở dữ liệu cho RetroBoard.
...
```

Bạn là chất keo kết dính. Bạn sao chép-dán đầu ra giữa các agent, theo dõi những gì đã xong và hy vọng không đánh mất ngữ cảnh dọc đường. Cách này ổn với dự án nhỏ, nhưng sẽ đổ vỡ khi:

- Phiên hết hạn và bạn mất đầu ra
- Nhiều agent cần cùng một ngữ cảnh
- QA không đạt và bạn cần quay lại trạng thái trước
- Dự án kéo dài nhiều ngày hoặc nhiều tuần qua nhiều phiên

## Cách khắc phục

Khi đã cài máy chủ bộ nhớ MCP, các agent lưu sản phẩm bàn giao vào bộ nhớ và tự động lấy ra thứ mình cần. Bàn giao trở thành:

```
Kích hoạt Backend Architect.

Dự án: RetroBoard. Hãy nhớ lại ngữ cảnh trước đây của dự án này
và thiết kế API cùng schema cơ sở dữ liệu.
```

Agent tìm ngữ cảnh RetroBoard trong bộ nhớ, thấy kế hoạch sprint và bản tóm tắt nghiên cứu do các agent trước lưu, rồi tiếp tục từ đó.

## Thiết lập

Cài bất kỳ máy chủ bộ nhớ tương thích MCP nào hỗ trợ các thao tác `remember`, `recall` và `rollback`. Xem [integrations/mcp-memory/README.md](../integrations/mcp-memory/README.md) để biết cách thiết lập.

## Kịch bản

Giống quy trình tiêu chuẩn: công cụ retrospective SaaS (RetroBoard), 4 tuần đến MVP, một lập trình viên.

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

Mỗi agent có mục Memory Integration trong prompt (xem [integrations/mcp-memory/README.md](../integrations/mcp-memory/README.md) để biết cách thêm).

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
Khi xong, hãy ghi nhớ kế hoạch sprint và gắn thẻ cho dự án này.
```

Sprint Prioritizer tạo kế hoạch sprint và lưu vào bộ nhớ với các thẻ `sprint-prioritizer`, `retroboard` và `sprint-plan`.

**Bước 2 — Kích hoạt UX Researcher (song song)**

```
Kích hoạt UX Researcher.

Tôi đang xây công cụ retrospective cho đội làm việc từ xa (5-20 người).
Đối thủ: EasyRetro, Retrium, Parabol.

Hãy phân tích nhanh đối thủ và xác định:
1. Những tính năng nào là bắt buộc phải có
2. Đối thủ còn yếu ở đâu
3. Một điểm khác biệt chúng ta có thể làm chủ

Xuất một bản tóm tắt nghiên cứu dài 1 trang. Khi xong, hãy ghi nhớ và gắn thẻ cho dự án này.
```

UX Researcher lưu bản tóm tắt nghiên cứu với các thẻ `ux-researcher`, `retroboard` và `research-brief`.

**Bước 3 — Bàn giao cho Backend Architect**

```
Kích hoạt Backend Architect.

Dự án: RetroBoard. Hãy nhớ lại kế hoạch sprint và bản tóm tắt nghiên cứu từ các agent trước.
Công nghệ: Node.js, Express, PostgreSQL, Socket.io cho thời gian thực.

Thiết kế:
1. Schema cơ sở dữ liệu (SQL)
2. Danh sách endpoint REST API
3. Sự kiện WebSocket cho cập nhật bảng theo thời gian thực
4. Đề xuất chiến lược xác thực

Hãy ghi nhớ từng sản phẩm bàn giao, gắn thẻ cho dự án này và cho frontend-developer.
```

Backend Architect tự động nhớ lại kế hoạch sprint và bản tóm tắt nghiên cứu từ bộ nhớ. Không cần sao chép-dán. Nó lưu schema và đặc tả API với các thẻ `backend-architect`, `retroboard`, `api-spec` và `frontend-developer`.

### Tuần 2: Xây tính năng cốt lõi

**Bước 4 — Kích hoạt Frontend Developer + Rapid Prototyper**

```
Kích hoạt Frontend Developer.

Dự án: RetroBoard. Hãy nhớ lại đặc tả API và schema từ Backend Architect.

Xây dựng ứng dụng React RetroBoard:
- Công nghệ: React, TypeScript, Tailwind, Socket.io-client
- Trang: Login, Dashboard, Board view
- Component: RetroCard, VoteButton, ActionItem, BoardColumn

Bắt đầu với Board view, vì đó là trải nghiệm cốt lõi.
Tập trung vào thời gian thực: khi một người thêm thẻ, mọi người đều thấy.
Hãy ghi nhớ tiến độ và gắn thẻ cho dự án này.
```

Frontend Developer lấy đặc tả API từ bộ nhớ và xây dựng theo đó.

**Bước 5 — Kiểm chứng thực tế ở giữa chặng**

```
Kích hoạt Reality Checker.

Dự án: RetroBoard. Chúng tôi đang ở tuần 2 trong 4 tuần xây MVP.

Hãy nhớ lại mọi sản phẩm bàn giao của các agent trước cho dự án này.

Đánh giá:
1. Có thực tế để phát hành trong 2 tuần nữa không?
2. Nên cắt gì để kịp hạn?
3. Có nợ kỹ thuật nào sẽ gây họa khi ra mắt không?

Hãy ghi nhớ kết luận và gắn thẻ cho dự án này.
```

Reality Checker thấy được toàn bộ những gì đã tạo ra đến nay (kế hoạch sprint, bản tóm tắt nghiên cứu, schema, đặc tả API và tiến độ frontend) mà bạn không phải gom lại và dán tất cả.

### Tuần 3: Hoàn thiện + landing page

**Bước 6 — Frontend Developer tiếp tục, Growth Hacker bắt đầu**

```
Kích hoạt Growth Hacker.

Sản phẩm: RetroBoard, công cụ retrospective cho đội nhóm, ra mắt sau 1 tuần.
Đối tượng: Quản lý kỹ thuật và scrum master ở công ty ưu tiên làm việc từ xa.
Ngân sách: 0 USD (chỉ ra mắt tự nhiên).

Hãy nhớ lại ngữ cảnh dự án và kết luận của Reality Checker.

Hãy lập kế hoạch ra mắt:
1. Nội dung landing page (hero, tính năng, CTA)
2. Kênh ra mắt (Product Hunt, Reddit, Hacker News, Twitter)
3. Trình tự ra mắt theo từng ngày
4. Chỉ số cần theo dõi trong tuần 1

Hãy ghi nhớ kế hoạch ra mắt và gắn thẻ cho dự án này.
```

### Tuần 4: Ra mắt

**Bước 7 — Kiểm chứng thực tế lần cuối**

```
Kích hoạt Reality Checker.

Dự án: RetroBoard, sẵn sàng ra mắt.

Hãy nhớ lại toàn bộ ngữ cảnh dự án, các kết luận trước và kế hoạch ra mắt.

Đánh giá mức sẵn sàng production:
- URL đang chạy: [url]
- Đã tạo tài khoản thử: có
- Theo dõi lỗi: đã cấu hình Sentry
- Sao lưu cơ sở dữ liệu: tự động hằng ngày

Hãy đi qua danh sách kiểm tra ra mắt và đưa ra quyết định GO / NO-GO.
Yêu cầu bằng chứng cho từng tiêu chí.
```

### Khi QA không đạt: Rollback

Trong quy trình tiêu chuẩn, khi Reality Checker từ chối một sản phẩm, bạn quay lại agent chịu trách nhiệm và cố giải thích điều gì đã sai. Với bộ nhớ, vòng phục hồi chặt chẽ hơn:

```
Kích hoạt Backend Architect.

Dự án: RetroBoard. Reality Checker đã nêu vấn đề với thiết kế API.
Hãy nhớ lại phản hồi của Reality Checker và đặc tả API trước đây của bạn.
Quay về schema tốt gần nhất đã biết và xử lý các vấn đề cụ thể được nêu.
Khi xong, hãy ghi nhớ các sản phẩm đã cập nhật.
```

Backend Architect thấy chính xác điều Reality Checker đã nêu, nhớ lại công việc trước đây của mình, quay về một checkpoint và tạo bản sửa, tất cả mà bạn không phải tự theo dõi phiên bản.

## Trước và sau

| Khía cạnh | Quy trình tiêu chuẩn | Có bộ nhớ |
|--------|------------------|-------------|
| **Bàn giao** | Sao chép-dán toàn bộ đầu ra giữa các agent | Agent tự động nhớ lại thứ mình cần |
| **Mất ngữ cảnh** | Phiên hết hạn là mất tất cả | Ký ức tồn tại qua các phiên |
| **Ngữ cảnh đa agent** | Tự gom ngữ cảnh từ N agent | Agent tìm trong bộ nhớ theo thẻ dự án |
| **Phục hồi khi QA không đạt** | Tự mô tả điều gì đã sai | Agent nhớ lại phản hồi + rollback |
| **Dự án nhiều ngày** | Dựng lại ngữ cảnh ở mỗi phiên | Agent tiếp tục từ chỗ đã dừng |
| **Thiết lập cần có** | Không | Cài máy chủ bộ nhớ MCP |

## Khuôn mẫu chính

1. **Gắn thẻ mọi thứ bằng tên dự án**: Nhờ đó việc nhớ lại mới hoạt động. Mọi ký ức đều được gắn thẻ `retroboard` (hoặc tên dự án của bạn).
2. **Gắn thẻ sản phẩm cho agent nhận**: Khi Backend Architect hoàn thành đặc tả API, nó gắn thẻ `frontend-developer` để Frontend Developer tìm thấy khi nhớ lại.
3. **Reality Checker thấy toàn cảnh**: Vì mọi agent đều lưu công việc vào bộ nhớ, Reality Checker có thể nhớ lại mọi thứ của dự án mà bạn không cần gom lại.
4. **Rollback thay cho hoàn tác thủ công**: Khi có lỗi, hãy quay về checkpoint gần nhất thay vì cố tìm xem điều gì đã thay đổi.

## Mẹo

- Bạn không cần sửa mọi agent cùng lúc. Hãy bắt đầu thêm Memory Integration cho những agent bạn dùng nhiều nhất rồi mở rộng dần.
- Chỉ dẫn bộ nhớ là prompt, không phải mã. LLM diễn giải chúng và gọi công cụ MCP khi cần. Bạn có thể chỉnh câu chữ theo phong cách của mình.
- Bất kỳ máy chủ bộ nhớ tương thích MCP nào hỗ trợ các công cụ `remember`, `recall`, `rollback` và `search` đều dùng được với quy trình này.
