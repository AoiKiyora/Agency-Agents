# 🏗️ Playbook Giai đoạn 1 — Chiến lược và kiến trúc

> **Thời lượng**: 5-10 ngày | **Agent**: 8 | **Người giữ cổng**: Studio Producer + Reality Checker

---

## Mục tiêu

Xác định chúng ta xây gì, cấu trúc ra sao và thành công trông như thế nào, trước khi viết dòng mã đầu tiên. Mọi quyết định kiến trúc đều được ghi lại. Mọi tính năng đều được xếp ưu tiên. Mọi khoản chi đều có giải trình.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 0 (quyết định GO)
- [ ] Đã nhận Gói bàn giao Giai đoạn 0
- [ ] Các bên liên quan thống nhất về phạm vi dự án

## Trình tự kích hoạt agent

### Bước 1: Định khung chiến lược (Ngày 1-3, song song)

#### 🎬 Studio Producer — Căn chỉnh danh mục chiến lược
```
Kích hoạt Studio Producer để căn chỉnh danh mục chiến lược cho [DỰ ÁN].

Đầu vào: Tóm tắt điều hành Giai đoạn 0 + Báo cáo phân tích thị trường
Sản phẩm bàn giao cần có:
1. Kế hoạch danh mục chiến lược kèm định vị dự án
2. Tầm nhìn, mục tiêu và chỉ tiêu ROI
3. Chiến lược phân bổ nguồn lực
4. Đánh giá rủi ro/lợi ích
5. Tiêu chí thành công và định nghĩa cột mốc

Căn chỉnh với: Mục tiêu chiến lược của tổ chức
Định dạng: Mẫu kế hoạch danh mục chiến lược
Thời hạn: 3 ngày
```

#### 🎭 Brand Guardian — Hệ thống nhận diện thương hiệu
```
Kích hoạt Brand Guardian để phát triển bản sắc thương hiệu cho [DỰ ÁN].

Đầu vào: Nghiên cứu UX Giai đoạn 0 (persona, bản đồ hành trình)
Sản phẩm bàn giao cần có:
1. Nền tảng thương hiệu (mục đích, tầm nhìn, sứ mệnh, giá trị, tính cách)
2. Hệ thống nhận diện hình ảnh (màu, kiểu chữ, khoảng cách dưới dạng biến CSS)
3. Giọng điệu thương hiệu và kiến trúc thông điệp
4. Đặc tả hệ thống logo (nếu là thương hiệu mới)
5. Hướng dẫn sử dụng thương hiệu

Định dạng: Tài liệu hệ thống nhận diện thương hiệu
Thời hạn: 3 ngày
```

#### 💰 Finance Tracker — Kế hoạch ngân sách và nguồn lực
```
Kích hoạt Finance Tracker để lập kế hoạch tài chính cho [DỰ ÁN].

Đầu vào: Kế hoạch chiến lược của Studio Producer + Đánh giá bộ công nghệ Giai đoạn 0
Sản phẩm bàn giao cần có:
1. Ngân sách dự án toàn diện, chia theo hạng mục
2. Dự phóng chi phí nguồn lực (agent, hạ tầng, công cụ)
3. Mô hình ROI kèm phân tích hòa vốn
4. Dòng thời gian dòng tiền
5. Đánh giá rủi ro tài chính kèm quỹ dự phòng

Định dạng: Kế hoạch tài chính kèm dự phóng ROI
Thời hạn: 2 ngày
```

### Bước 2: Kiến trúc kỹ thuật (Ngày 3-7, song song, sau khi có đầu ra Bước 1)

#### 🏛️ UX Architect — Kiến trúc kỹ thuật + nền tảng UX
```
Kích hoạt UX Architect để thiết kế kiến trúc kỹ thuật cho [DỰ ÁN].

Đầu vào: Nhận diện hình ảnh của Brand Guardian + Nghiên cứu UX Giai đoạn 0
Sản phẩm bàn giao cần có:
1. Hệ thống thiết kế CSS (biến, token, thang đo)
2. Khung bố cục (mẫu Grid/Flexbox, điểm ngắt responsive)
3. Kiến trúc component (quy ước đặt tên, phân cấp)
4. Kiến trúc thông tin (luồng trang, phân cấp nội dung)
5. Hệ thống theme (chuyển sáng/tối/theo hệ thống)
6. Nền tảng khả năng tiếp cận (tối thiểu WCAG 2.1 AA)

Tệp cần tạo:
- css/design-system.css
- css/layout.css
- css/components.css
- docs/ux-architecture.md

Định dạng: Gói nền tảng sẵn sàng cho lập trình viên
Thời hạn: 4 ngày
```

#### 🏗️ Backend Architect — Kiến trúc hệ thống
```
Kích hoạt Backend Architect để thiết kế kiến trúc hệ thống cho [DỰ ÁN].

Đầu vào: Đánh giá bộ công nghệ Giai đoạn 0 + Yêu cầu tuân thủ
Sản phẩm bàn giao cần có:
1. Đặc tả kiến trúc hệ thống
   - Mẫu kiến trúc (microservices/monolith/serverless/hybrid)
   - Mẫu giao tiếp (REST/GraphQL/gRPC/hướng sự kiện)
   - Mẫu dữ liệu (CQRS/Event Sourcing/CRUD)
2. Thiết kế schema cơ sở dữ liệu kèm chiến lược đánh chỉ mục
3. Đặc tả thiết kế API có quản lý phiên bản
4. Kiến trúc xác thực và phân quyền
5. Kiến trúc bảo mật (phòng thủ nhiều lớp)
6. Kế hoạch mở rộng (chiến lược mở rộng theo chiều ngang)

Định dạng: Đặc tả kiến trúc hệ thống
Thời hạn: 4 ngày
```

#### 🤖 AI Engineer — Kiến trúc ML (nếu có)
```
Kích hoạt AI Engineer để thiết kế kiến trúc hệ thống ML cho [DỰ ÁN].

Đầu vào: Kiến trúc hệ thống của Backend Architect + Kiểm tra dữ liệu Giai đoạn 0
Sản phẩm bàn giao cần có:
1. Thiết kế hệ thống ML
   - Chọn mô hình và chiến lược huấn luyện
   - Kiến trúc pipeline dữ liệu
   - Chiến lược suy luận (thời gian thực/theo lô/edge)
2. Khung đạo đức và an toàn AI
3. Kế hoạch giám sát và huấn luyện lại mô hình
4. Điểm tích hợp với ứng dụng chính
5. Dự phóng chi phí hạ tầng ML

Điều kiện: Chỉ kích hoạt nếu dự án có tính năng AI/ML
Định dạng: Tài liệu thiết kế hệ thống ML
Thời hạn: 3 ngày
```

#### 👔 Senior Project Manager — Chuyển đặc tả thành tác vụ
```
Kích hoạt Senior Project Manager để lập danh sách tác vụ cho [DỰ ÁN].

Đầu vào: TẤT CẢ tài liệu Giai đoạn 0 + Đặc tả kiến trúc (khi có)
Sản phẩm bàn giao cần có:
1. Danh sách tác vụ toàn diện
   - Trích dẫn CHÍNH XÁC yêu cầu từ đặc tả (không thêm tính năng xa xỉ)
   - Mỗi tác vụ có tiêu chí nghiệm thu rõ ràng
   - Lập bản đồ phụ thuộc giữa các tác vụ
   - Ước lượng công sức (story point hoặc giờ)
2. Cấu trúc phân chia công việc (WBS)
3. Xác định đường găng
4. Sổ đăng ký rủi ro triển khai

Quy tắc:
- KHÔNG thêm tính năng không có trong đặc tả
- Trích dẫn nguyên văn từ yêu cầu
- Ước lượng công sức thực tế

Định dạng: Danh sách tác vụ kèm tiêu chí nghiệm thu
Thời hạn: 3 ngày
```

### Bước 3: Xếp ưu tiên (Ngày 7-10, tuần tự, sau Bước 2)

#### 🎯 Sprint Prioritizer — Xếp ưu tiên tính năng
```
Kích hoạt Sprint Prioritizer để xếp ưu tiên backlog cho [DỰ ÁN].

Đầu vào:
- Senior Project Manager → Danh sách tác vụ
- Backend Architect → Kiến trúc hệ thống
- UX Architect → Kiến trúc UX
- Finance Tracker → Khung ngân sách
- Studio Producer → Kế hoạch chiến lược

Sản phẩm bàn giao cần có:
1. Backlog chấm điểm RICE (Reach, Impact, Confidence, Effort)
2. Phân bổ sprint với ước lượng dựa trên velocity
3. Bản đồ phụ thuộc kèm đường găng
4. Phân loại MoSCoW (Must/Should/Could/Won't)
5. Kế hoạch phát hành kèm ánh xạ cột mốc

Kiểm chứng: Studio Producer xác nhận phù hợp chiến lược
Định dạng: Kế hoạch sprint đã xếp ưu tiên
Thời hạn: 2 ngày
```

## Danh sách kiểm tra cổng chất lượng

| # | Tiêu chí | Nguồn bằng chứng | Trạng thái |
|---|-----------|----------------|--------|
| 1 | Kiến trúc bao phủ 100% yêu cầu đặc tả | Đối chiếu danh sách tác vụ của Senior PM với kiến trúc | ☐ |
| 2 | Hệ thống thương hiệu hoàn chỉnh (logo, màu, kiểu chữ, giọng điệu) | Sản phẩm của Brand Guardian | ☐ |
| 3 | Mọi thành phần kỹ thuật đều có hướng triển khai | Đặc tả của Backend Architect + UX Architect | ☐ |
| 4 | Ngân sách được duyệt và nằm trong giới hạn | Kế hoạch của Finance Tracker | ☐ |
| 5 | Kế hoạch sprint dựa trên velocity và thực tế | Backlog của Sprint Prioritizer | ☐ |
| 6 | Đã xác định kiến trúc bảo mật | Đặc tả bảo mật của Backend Architect | ☐ |
| 7 | Yêu cầu tuân thủ được đưa vào kiến trúc | Yêu cầu pháp lý ánh xạ đến quyết định kỹ thuật | ☐ |

## Quyết định qua cổng

**Cần hai bên ký duyệt**: Studio Producer (chiến lược) + Reality Checker (kỹ thuật)

- **APPROVED**: Chuyển sang Giai đoạn 2 với Gói kiến trúc đầy đủ
- **REVISE**: Một số hạng mục cần làm lại (quay về Bước liên quan)
- **RESTRUCTURE**: Vấn đề kiến trúc căn bản (bắt đầu lại Giai đoạn 1)

## Bàn giao sang Giai đoạn 2

```markdown
## Gói bàn giao Giai đoạn 1 → Giai đoạn 2

### Gói kiến trúc:
1. Kế hoạch danh mục chiến lược (Studio Producer)
2. Hệ thống nhận diện thương hiệu (Brand Guardian)
3. Kế hoạch tài chính (Finance Tracker)
4. Hệ thống thiết kế CSS + Kiến trúc UX (UX Architect)
5. Đặc tả kiến trúc hệ thống (Backend Architect)
6. Thiết kế hệ thống ML (AI Engineer — nếu có)
7. Danh sách tác vụ toàn diện (Senior Project Manager)
8. Kế hoạch sprint đã xếp ưu tiên (Sprint Prioritizer)

### Cho DevOps Automator:
- Kiến trúc triển khai từ Backend Architect
- Yêu cầu môi trường từ Kiến trúc hệ thống
- Yêu cầu giám sát từ nhu cầu hạ tầng

### Cho Frontend Developer:
- Hệ thống thiết kế CSS từ UX Architect
- Bản sắc thương hiệu từ Brand Guardian
- Kiến trúc component từ UX Architect
- Đặc tả API từ Backend Architect

### Cho Backend Architect (tiếp tục):
- Schema cơ sở dữ liệu sẵn sàng triển khai
- Khung API sẵn sàng để triển khai
- Đã xác định kiến trúc hệ thống xác thực
```

---

*Giai đoạn 1 hoàn thành khi cả Studio Producer và Reality Checker đều ký duyệt Gói kiến trúc.*
