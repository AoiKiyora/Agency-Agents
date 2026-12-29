# 🏢 Runbook: Phát triển tính năng doanh nghiệp

> **Chế độ**: NEXUS-Sprint | **Thời lượng**: 6-12 tuần | **Agent**: 20-30

---

## Kịch bản

Bạn đang thêm một tính năng lớn vào sản phẩm doanh nghiệp hiện có. Tuân thủ, bảo mật và cổng chất lượng là điều không thể thương lượng. Nhiều bên liên quan cần thống nhất. Tính năng phải tích hợp liền mạch với hệ thống hiện có.

## Đội hình agent

### Đội nòng cốt
| Agent | Vai trò |
|-------|------|
| Agents Orchestrator | Điều khiển pipeline |
| Project Shepherd | Phối hợp liên chức năng |
| Senior Project Manager | Chuyển đặc tả thành tác vụ |
| Sprint Prioritizer | Quản lý backlog |
| UX Architect | Nền tảng kỹ thuật |
| UX Researcher | Kiểm chứng với người dùng |
| UI Designer | Thiết kế component |
| Frontend Developer | Triển khai UI |
| Backend Architect | API và tích hợp hệ thống |
| Senior Developer | Triển khai phần phức tạp |
| DevOps Automator | CI/CD và triển khai |
| Evidence Collector | QA trực quan |
| API Tester | Kiểm chứng endpoint |
| Reality Checker | Cổng chất lượng cuối cùng |
| Performance Benchmarker | Kiểm thử tải |

### Tuân thủ và quản trị
| Agent | Vai trò |
|-------|------|
| Legal Compliance Checker | Tuân thủ quy định |
| Brand Guardian | Nhất quán thương hiệu |
| Finance Tracker | Theo dõi ngân sách |
| Executive Summary Generator | Báo cáo cho các bên liên quan |

### Bảo đảm chất lượng
| Agent | Vai trò |
|-------|------|
| Test Results Analyzer | Chỉ số chất lượng |
| Workflow Optimizer | Cải tiến quy trình |
| Experiment Tracker | Thử nghiệm A/B |

## Kế hoạch thực thi

### Giai đoạn 1: Yêu cầu và kiến trúc (Tuần 1-2)

```
Tuần 1: Thống nhất các bên liên quan
├── Project Shepherd → Phân tích các bên liên quan + kế hoạch truyền thông
├── UX Researcher → Nghiên cứu người dùng về nhu cầu tính năng
├── Legal Compliance Checker → Rà soát yêu cầu tuân thủ
├── Senior Project Manager → Chuyển đặc tả thành tác vụ
└── Finance Tracker → Khung ngân sách

Tuần 2: Kiến trúc kỹ thuật
├── UX Architect → Nền tảng UX + kiến trúc component
├── Backend Architect → Kiến trúc hệ thống + kế hoạch tích hợp
├── UI Designer → Thiết kế component + cập nhật hệ thống thiết kế
├── Sprint Prioritizer → Backlog chấm điểm theo RICE
├── Brand Guardian → Đánh giá tác động thương hiệu
└── Cổng chất lượng: Rà soát kiến trúc (Project Shepherd + Reality Checker)
```

### Giai đoạn 2: Nền móng (Tuần 3)

```
├── DevOps Automator → Pipeline nhánh tính năng + feature flag
├── Frontend Developer → Dựng khung component
├── Backend Architect → Khung API + migration cơ sở dữ liệu
├── Infrastructure Maintainer → Thiết lập môi trường staging
└── Cổng chất lượng: Nền móng được xác minh (Evidence Collector)
```

### Giai đoạn 3: Xây dựng (Tuần 4-9)

```
Sprint 1-3 (Tuần 4-9):
├── Agents Orchestrator → Quản lý vòng lặp Dev↔QA
├── Frontend Developer → Triển khai UI (từng tác vụ)
├── Backend Architect → Triển khai API (từng tác vụ)
├── Senior Developer → Tính năng phức tạp/cao cấp
├── Evidence Collector → QA mọi tác vụ (ảnh chụp màn hình)
├── API Tester → Kiểm chứng endpoint cho mọi tác vụ API
├── Experiment Tracker → Thiết lập thử nghiệm A/B cho tính năng chính
│
├── Hai tuần một lần:
│   ├── Project Shepherd → Cập nhật tình trạng cho các bên liên quan
│   ├── Executive Summary Generator → Báo cáo ngắn cho lãnh đạo
│   └── Finance Tracker → Theo dõi ngân sách
│
└── Sprint Review có demo cho các bên liên quan
```

### Giai đoạn 4: Gia cố (Tuần 10-11)

```
Tuần 10: Thu thập bằng chứng
├── Evidence Collector → Bộ ảnh chụp màn hình đầy đủ
├── API Tester → Bộ kiểm thử hồi quy hoàn chỉnh
├── Performance Benchmarker → Kiểm thử tải ở mức gấp 10 lần lưu lượng
├── Legal Compliance Checker → Kiểm tra tuân thủ lần cuối
├── Test Results Analyzer → Dashboard chỉ số chất lượng
└── Infrastructure Maintainer → Mức sẵn sàng production

Tuần 11: Phán quyết cuối cùng
├── Reality Checker → Kiểm thử tích hợp (mặc định: NEEDS WORK)
├── Chu kỳ sửa lỗi nếu cần (2-3 ngày)
├── Xác minh lại
└── Executive Summary Generator → Khuyến nghị Go/No-Go
```

### Giai đoạn 5: Phát hành dần (Tuần 12)

```
├── DevOps Automator → Triển khai canary (5% → 25% → 100%)
├── Infrastructure Maintainer → Giám sát thời gian thực
├── Analytics Reporter → Theo dõi mức độ sử dụng tính năng
├── Support Responder → Hỗ trợ người dùng cho tính năng mới
├── Feedback Synthesizer → Thu thập phản hồi ban đầu
└── Executive Summary Generator → Báo cáo ra mắt
```

## Nhịp truyền thông với các bên liên quan

| Đối tượng | Tần suất | Agent | Định dạng |
|----------|-----------|-------|--------|
| Lãnh đạo bảo trợ | Hai tuần một lần | Executive Summary Generator | Tóm tắt SCQA (≤500 từ) |
| Đội sản phẩm | Hằng tuần | Project Shepherd | Báo cáo tình trạng |
| Đội kỹ thuật | Hằng ngày | Agents Orchestrator | Tình trạng pipeline |
| Đội tuân thủ | Hằng tháng | Legal Compliance Checker | Tình trạng tuân thủ |
| Tài chính | Hằng tháng | Finance Tracker | Báo cáo ngân sách |

## Yêu cầu chất lượng

| Yêu cầu | Ngưỡng | Xác minh |
|-------------|-----------|-------------|
| Độ phủ mã | > 80% | Test Results Analyzer |
| Thời gian phản hồi API | P95 < 200ms | Performance Benchmarker |
| Khả năng tiếp cận | WCAG 2.1 AA | Evidence Collector |
| Bảo mật | Không có lỗ hổng nghiêm trọng | Legal Compliance Checker |
| Nhất quán thương hiệu | Tuân thủ từ 95% | Brand Guardian |
| Tuân thủ đặc tả | 100% | Reality Checker |
| Chịu tải | Gấp 10 lần lưu lượng hiện tại | Performance Benchmarker |

## Quản lý rủi ro

| Rủi ro | Xác suất | Tác động | Giảm thiểu | Phụ trách |
|------|------------|--------|-----------|-------|
| Độ phức tạp tích hợp | Cao | Cao | Kiểm thử tích hợp sớm, có API Tester trong mọi sprint | Backend Architect |
| Phình phạm vi | Trung bình | Cao | Sprint Prioritizer áp dụng MoSCoW, Project Shepherd quản lý thay đổi | Sprint Prioritizer |
| Vấn đề tuân thủ | Trung bình | Nghiêm trọng | Legal Compliance Checker tham gia từ ngày đầu | Legal Compliance Checker |
| Suy giảm hiệu năng | Trung bình | Cao | Performance Benchmarker kiểm thử ở mọi sprint | Performance Benchmarker |
| Các bên liên quan không đồng thuận | Thấp | Cao | Báo cáo lãnh đạo hai tuần một lần, Project Shepherd điều phối | Project Shepherd |
