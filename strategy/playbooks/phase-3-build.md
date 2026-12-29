# 🔨 Playbook Giai đoạn 3 — Xây dựng và lặp

> **Thời lượng**: 2-12 tuần (tùy phạm vi) | **Agent**: 15-30+ | **Người giữ cổng**: Agents Orchestrator

---

## Mục tiêu

Triển khai mọi tính năng qua các vòng lặp Dev↔QA liên tục. Mọi tác vụ đều được kiểm chứng trước khi bắt đầu tác vụ kế tiếp. Đây là nơi diễn ra phần lớn công việc và là nơi sự điều phối của NEXUS mang lại nhiều giá trị nhất.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 2 (nền móng được xác minh)
- [ ] Có backlog của Sprint Prioritizer kèm điểm RICE
- [ ] Pipeline CI/CD hoạt động
- [ ] Hệ thống thiết kế và thư viện component sẵn sàng
- [ ] Khung API có hệ thống xác thực sẵn sàng

## Vòng lặp Dev↔QA — Cơ chế cốt lõi

Agents Orchestrator quản lý mọi tác vụ theo chu trình sau:

```
VỚI MỖI tác vụ TRONG sprint_backlog (xếp theo điểm RICE):

  1. GIAO tác vụ cho agent lập trình phù hợp (xem ma trận phân công)
  2. Lập trình viên TRIỂN KHAI tác vụ
  3. Evidence Collector KIỂM THỬ tác vụ
     - Ảnh chụp màn hình (desktop, máy tính bảng, di động)
     - Xác minh chức năng theo tiêu chí nghiệm thu
     - Kiểm tra nhất quán thương hiệu
  4. NẾU kết luận == PASS:
       Đánh dấu tác vụ hoàn thành
       Chuyển sang tác vụ kế tiếp
     NẾU KHÔNG, kết luận == FAIL VÀ số lần thử < 3:
       Gửi phản hồi QA cho lập trình viên
       Lập trình viên SỬA các vấn đề cụ thể
       Quay lại bước 3
     NẾU KHÔNG, số lần thử >= 3:
       CHUYỂN CẤP đến Agents Orchestrator
       Orchestrator quyết định: giao lại, chia nhỏ, hoãn hoặc chấp nhận
  5. CẬP NHẬT báo cáo tình trạng pipeline
```

## Ma trận phân công agent

### Phân công lập trình chính

| Loại tác vụ | Agent chính | Agent dự phòng | Agent QA |
|--------------|--------------|-------------|----------|
| **React/Vue/Angular UI** | Frontend Developer | Rapid Prototyper | Evidence Collector |
| **REST/GraphQL API** | Backend Architect | Senior Developer | API Tester |
| **Thao tác cơ sở dữ liệu** | Backend Architect | — | API Tester |
| **Di động (iOS/Android)** | Mobile App Builder | — | Evidence Collector |
| **Mô hình/pipeline ML** | AI Engineer | — | Test Results Analyzer |
| **CI/CD/Hạ tầng** | DevOps Automator | Infrastructure Maintainer | Performance Benchmarker |
| **Tính năng cao cấp/phức tạp** | Senior Developer | Backend Architect | Evidence Collector |
| **Nguyên mẫu nhanh/POC** | Rapid Prototyper | Frontend Developer | Evidence Collector |
| **WebXR/nhập vai** | XR Immersive Developer | — | Evidence Collector |
| **visionOS** | visionOS Spatial Engineer | macOS Spatial/Metal Engineer | Evidence Collector |
| **Điều khiển buồng lái** | XR Cockpit Interaction Specialist | XR Interface Architect | Evidence Collector |
| **Công cụ CLI/terminal** | Terminal Integration Specialist | — | API Tester |
| **Trí tuệ mã nguồn** | LSP/Index Engineer | — | Test Results Analyzer |
| **Tối ưu hiệu năng** | Performance Benchmarker | Infrastructure Maintainer | Performance Benchmarker |

### Hỗ trợ chuyên gia (kích hoạt khi cần)

| Chuyên gia | Khi nào kích hoạt | Yếu tố kích hoạt |
|-----------|-----------------|---------|
| UI Designer | Component cần tinh chỉnh hình ảnh | Lập trình viên cần hướng dẫn thiết kế |
| Whimsy Injector | Tính năng cần thêm niềm vui/cá tính | Đánh giá UX nhận ra cơ hội |
| Visual Storyteller | Cần nội dung kể chuyện bằng hình ảnh | Nội dung cần tài nguyên hình ảnh |
| Brand Guardian | Lo ngại về nhất quán thương hiệu | QA phát hiện lệch thương hiệu |
| XR Interface Architect | Cần thiết kế tương tác không gian | Tính năng XR cần hướng dẫn UX |
| Analytics Reporter | Cần phân tích dữ liệu sâu | Tính năng cần tích hợp phân tích |

## Các luồng xây dựng song song

Với triển khai NEXUS-Full, bốn luồng chạy đồng thời:

### Luồng A: Phát triển sản phẩm cốt lõi
```
Quản lý: Agents Orchestrator (vòng lặp Dev↔QA)
Agent: Frontend Developer, Backend Architect, AI Engineer,
        Mobile App Builder, Senior Developer
QA: Evidence Collector, API Tester, Test Results Analyzer

Nhịp sprint: sprint 2 tuần
Hằng ngày: Triển khai tác vụ + kiểm chứng QA
Cuối sprint: Sprint review + retrospective
```

### Luồng B: Chuẩn bị tăng trưởng và marketing
```
Quản lý: Project Shepherd
Agent: Growth Hacker, Content Creator, Social Media Strategist,
        App Store Optimizer

Nhịp sprint: Bám theo cột mốc của Luồng A
Hoạt động:
- Growth Hacker → Thiết kế vòng lặp lan truyền và cơ chế giới thiệu
- Content Creator → Xây pipeline nội dung ra mắt
- Social Media Strategist → Lập kế hoạch chiến dịch đa nền tảng
- App Store Optimizer → Chuẩn bị trang trên cửa hàng ứng dụng (nếu là di động)
```

### Luồng C: Chất lượng và vận hành
```
Quản lý: Agents Orchestrator
Agent: Evidence Collector, API Tester, Performance Benchmarker,
        Workflow Optimizer, Experiment Tracker

Hoạt động liên tục:
- Evidence Collector → QA bằng ảnh chụp màn hình cho mọi tác vụ
- API Tester → Kiểm chứng endpoint cho mọi tác vụ API
- Performance Benchmarker → Kiểm thử tải định kỳ
- Workflow Optimizer → Xác định điểm cải tiến quy trình
- Experiment Tracker → Thiết lập thử nghiệm A/B cho tính năng đã kiểm chứng
```

### Luồng D: Hoàn thiện thương hiệu và trải nghiệm
```
Quản lý: Brand Guardian
Agent: UI Designer, Brand Guardian, Visual Storyteller,
        Whimsy Injector

Hoạt động theo yếu tố kích hoạt:
- UI Designer → Tinh chỉnh component khi QA phát hiện vấn đề hình ảnh
- Brand Guardian → Kiểm tra nhất quán thương hiệu định kỳ
- Visual Storyteller → Tài nguyên kể chuyện bằng hình ảnh khi tính năng hoàn thành
- Whimsy Injector → Vi tương tác và khoảnh khắc thú vị
```

## Mẫu thực thi sprint

### Lập kế hoạch sprint (Ngày 1)

```
Kích hoạt Sprint Prioritizer:
1. Rà soát backlog với điểm RICE cập nhật
2. Chọn tác vụ cho sprint theo velocity của đội
3. Giao tác vụ cho agent lập trình
4. Xác định phụ thuộc và thứ tự
5. Đặt mục tiêu sprint và tiêu chí thành công

Đầu ra: Kế hoạch sprint kèm phân công tác vụ
```

### Thực thi hằng ngày (Ngày 2 đến Ngày N-1)

```
Agents Orchestrator quản lý:
1. Kiểm tra tình trạng tác vụ hiện tại
2. Thực thi vòng lặp Dev↔QA
3. Xác định và gỡ điểm nghẽn
4. Theo dõi và báo cáo tiến độ

Định dạng báo cáo tình trạng:
- Tác vụ hoàn thành hôm nay: [danh sách]
- Tác vụ đang QA: [danh sách]
- Tác vụ đang phát triển: [danh sách]
- Tác vụ bị chặn: [danh sách kèm lý do]
- Tỷ lệ đạt QA: [X/Y]
```

### Sprint Review (Ngày N)

```
Project Shepherd điều phối:
1. Demo các tính năng đã hoàn thành
2. Xem lại bằng chứng QA của từng tác vụ
3. Thu thập phản hồi của các bên liên quan
4. Cập nhật backlog theo bài học rút ra

Người tham gia: Mọi agent đang hoạt động + các bên liên quan
Đầu ra: Tóm tắt Sprint Review
```

### Sprint Retrospective

```
Workflow Optimizer điều phối:
1. Điều gì đã làm tốt?
2. Điều gì có thể cải thiện?
3. Sprint tới chúng ta sẽ thay đổi gì?
4. Chỉ số hiệu suất quy trình

Đầu ra: Việc cần làm từ retrospective
```

## Logic quyết định của Orchestrator

### Xử lý tác vụ không đạt

```
KHI tác vụ không đạt QA:
  NẾU lần thử == 1:
    → Gửi phản hồi QA cụ thể cho lập trình viên
    → Lập trình viên CHỈ sửa các vấn đề đã nêu
    → Nộp lại cho QA
    
  NẾU lần thử == 2:
    → Gửi phản hồi QA tích lũy
    → Cân nhắc: Agent lập trình này có phù hợp không?
    → Lập trình viên sửa với ngữ cảnh bổ sung
    → Nộp lại cho QA
    
  NẾU lần thử == 3:
    → CHUYỂN CẤP
    → Lựa chọn:
      a) Giao lại cho agent lập trình khác
      b) Chia tác vụ thành các tác vụ con nhỏ hơn
      c) Sửa lại cách tiếp cận/kiến trúc
      d) Chấp nhận với hạn chế đã biết (ghi lại)
      e) Hoãn sang sprint sau
    → Ghi lại quyết định và lý do
```

### Quản lý tác vụ song song

```
KHI nhiều tác vụ không phụ thuộc nhau:
  → Giao đồng thời cho các agent lập trình khác nhau
  → Mỗi agent chạy vòng lặp Dev↔QA độc lập
  → Orchestrator theo dõi mọi vòng lặp cùng lúc
  → Merge tác vụ hoàn thành theo thứ tự phụ thuộc

KHI tác vụ có phụ thuộc:
  → Chờ phụ thuộc đạt QA
  → Sau đó giao tác vụ phụ thuộc
  → Kèm ngữ cảnh phụ thuộc trong bàn giao
```

## Danh sách kiểm tra cổng chất lượng

| # | Tiêu chí | Nguồn bằng chứng | Trạng thái |
|---|-----------|----------------|--------|
| 1 | Mọi tác vụ sprint đạt QA (hoàn thành 100%) | Ảnh chụp của Evidence Collector cho từng tác vụ | ☐ |
| 2 | Mọi endpoint API đã được kiểm chứng | Báo cáo hồi quy của API Tester | ☐ |
| 3 | Đạt mức hiệu năng nền (P95 < 200ms) | Báo cáo của Performance Benchmarker | ☐ |
| 4 | Đã xác minh nhất quán thương hiệu (tuân thủ từ 95%) | Kiểm tra của Brand Guardian | ☐ |
| 5 | Không có lỗi nghiêm trọng (không còn P0/P1 mở) | Tóm tắt của Test Results Analyzer | ☐ |
| 6 | Đáp ứng mọi tiêu chí nghiệm thu | Xác minh từng tác vụ | ☐ |
| 7 | Đã review mã cho mọi PR | Bằng chứng từ lịch sử Git | ☐ |

## Quyết định qua cổng

**Người giữ cổng**: Agents Orchestrator

- **PASS**: Ứng dụng đủ tính năng → Kích hoạt Giai đoạn 4
- **CONTINUE**: Cần thêm sprint → Tiếp tục Giai đoạn 3
- **ESCALATE**: Vấn đề mang tính hệ thống → Studio Producer can thiệp

## Bàn giao sang Giai đoạn 4

```markdown
## Gói bàn giao Giai đoạn 3 → Giai đoạn 4

### Cho Reality Checker:
- Ứng dụng hoàn chỉnh (đã triển khai mọi tính năng)
- Mọi bằng chứng QA từ các vòng lặp Dev↔QA
- Kết quả hồi quy của API Tester
- Dữ liệu nền của Performance Benchmarker
- Kiểm tra nhất quán của Brand Guardian
- Danh sách vấn đề đã biết (nếu có hạn chế được chấp nhận)

### Cho Legal Compliance Checker:
- Chi tiết triển khai xử lý dữ liệu
- Triển khai chính sách quyền riêng tư
- Triển khai quản lý đồng thuận
- Các biện pháp bảo mật đã triển khai

### Cho Performance Benchmarker:
- URL ứng dụng để kiểm thử tải
- Mẫu lưu lượng dự kiến
- Ngân sách hiệu năng từ kiến trúc

### Cho Infrastructure Maintainer:
- Yêu cầu môi trường production
- Nhu cầu cấu hình mở rộng
- Ngưỡng cảnh báo giám sát
```

---

*Giai đoạn 3 hoàn thành khi mọi tác vụ sprint đạt QA, mọi endpoint API được kiểm chứng, đạt mức hiệu năng nền và không còn lỗi nghiêm trọng nào mở.*
