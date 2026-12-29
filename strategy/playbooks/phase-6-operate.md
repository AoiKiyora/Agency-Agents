# 🔄 Playbook Giai đoạn 6 — Vận hành và phát triển

> **Thời lượng**: Liên tục | **Agent**: 12+ (luân phiên) | **Quản trị**: Studio Producer

---

## Mục tiêu

Vận hành bền vững kèm cải tiến liên tục. Sản phẩm đã chạy thật, giờ hãy làm cho nó phát triển mạnh. Giai đoạn này không có ngày kết thúc; nó kéo dài chừng nào sản phẩm còn trên thị trường.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 5 (ra mắt ổn định)
- [ ] Đã nhận Gói bàn giao Giai đoạn 5
- [ ] Đã thiết lập nhịp vận hành
- [ ] Đã ghi lại chỉ số nền

## Nhịp vận hành

### Liên tục (luôn hoạt động)

| Agent | Trách nhiệm | SLA |
|-------|---------------|-----|
| **Infrastructure Maintainer** | Uptime, hiệu năng, bảo mật hệ thống | Uptime 99.9%, MTTR < 30 phút |
| **Support Responder** | Hỗ trợ khách hàng, giải quyết vấn đề | Phản hồi đầu tiên < 4 giờ |
| **DevOps Automator** | Pipeline triển khai, hotfix | Có thể triển khai nhiều lần/ngày |

### Hằng ngày

| Agent | Hoạt động | Đầu ra |
|-------|----------|--------|
| **Analytics Reporter** | Cập nhật dashboard KPI | Ảnh chụp chỉ số hằng ngày |
| **Support Responder** | Phân loại và giải quyết vấn đề | Tóm tắt ticket hỗ trợ |
| **Infrastructure Maintainer** | Kiểm tra sức khỏe hệ thống | Báo cáo tình trạng sức khỏe |

### Hằng tuần

| Agent | Hoạt động | Đầu ra |
|-------|----------|--------|
| **Analytics Reporter** | Phân tích hiệu quả hằng tuần | Báo cáo phân tích tuần |
| **Feedback Synthesizer** | Tổng hợp phản hồi người dùng | Tóm tắt phản hồi tuần |
| **Sprint Prioritizer** | Tinh chỉnh backlog + lập kế hoạch sprint | Kế hoạch sprint |
| **Growth Hacker** | Tối ưu kênh tăng trưởng | Báo cáo chỉ số tăng trưởng |
| **Project Shepherd** | Phối hợp giữa các đội | Cập nhật tình trạng tuần |

### Hai tuần một lần

| Agent | Hoạt động | Đầu ra |
|-------|----------|--------|
| **Feedback Synthesizer** | Phân tích phản hồi chuyên sâu | Báo cáo insight hai tuần |
| **Experiment Tracker** | Phân tích thử nghiệm A/B | Tóm tắt kết quả thí nghiệm |
| **Content Creator** | Thực thi lịch nội dung | Báo cáo nội dung đã xuất bản |

### Hằng tháng

| Agent | Hoạt động | Đầu ra |
|-------|----------|--------|
| **Executive Summary Generator** | Báo cáo cho ban điều hành | Tóm tắt điều hành tháng |
| **Finance Tracker** | Đánh giá kết quả tài chính | Báo cáo tài chính tháng |
| **Legal Compliance Checker** | Theo dõi quy định | Báo cáo tình trạng tuân thủ |
| **Trend Researcher** | Cập nhật thông tin thị trường | Bản tin thị trường tháng |
| **Brand Guardian** | Kiểm tra nhất quán thương hiệu | Báo cáo sức khỏe thương hiệu |

### Hằng quý

| Agent | Hoạt động | Đầu ra |
|-------|----------|--------|
| **Studio Producer** | Đánh giá danh mục chiến lược | Đánh giá chiến lược quý |
| **Workflow Optimizer** | Kiểm tra hiệu suất quy trình | Báo cáo tối ưu |
| **Performance Benchmarker** | Kiểm thử suy giảm hiệu năng | Báo cáo hiệu năng quý |
| **Tool Evaluator** | Rà soát bộ công nghệ | Đánh giá nợ kỹ thuật |

## Vòng cải tiến liên tục

```
ĐO LƯỜNG (Analytics Reporter)
    │
    ▼
PHÂN TÍCH (Feedback Synthesizer + Analytics Reporter)
    │
    ▼
LẬP KẾ HOẠCH (Sprint Prioritizer + Studio Producer)
    │
    ▼
XÂY DỰNG (vòng lặp Dev↔QA Giai đoạn 3 — chu kỳ nhỏ)
    │
    ▼
KIỂM CHỨNG (Evidence Collector + Reality Checker)
    │
    ▼
TRIỂN KHAI (DevOps Automator)
    │
    ▼
ĐO LƯỜNG (quay lại từ đầu)
```

### Phát triển tính năng trong Giai đoạn 6

Tính năng mới đi theo chu trình NEXUS rút gọn:

```
1. Sprint Prioritizer chọn tính năng từ backlog
2. Agent lập trình phù hợp triển khai
3. Evidence Collector kiểm chứng (vòng lặp Dev↔QA)
4. DevOps Automator phát hành (feature flag hoặc trực tiếp)
5. Experiment Tracker theo dõi (thử nghiệm A/B nếu có)
6. Analytics Reporter đo lường tác động
7. Feedback Synthesizer thu thập phản hồi người dùng
```

## Giao thức ứng phó sự cố

### Mức độ nghiêm trọng

| Mức | Định nghĩa | Thời gian phản hồi | Thẩm quyền quyết định |
|-------|-----------|--------------|-------------------|
| **P0 — Nguy cấp** | Dịch vụ sập, mất dữ liệu, vi phạm bảo mật | Ngay lập tức | Studio Producer |
| **P1 — Cao** | Tính năng lớn hỏng, suy giảm đáng kể | < 1 giờ | Project Shepherd |
| **P2 — Trung bình** | Vấn đề tính năng nhỏ, có cách tạm khắc phục | < 4 giờ | Agents Orchestrator |
| **P3 — Thấp** | Vấn đề thẩm mỹ, bất tiện nhỏ | Sprint kế tiếp | Sprint Prioritizer |

### Trình tự ứng phó sự cố

```
PHÁT HIỆN (Infrastructure Maintainer hoặc Support Responder)
    │
    ▼
PHÂN LOẠI (Agents Orchestrator)
    ├── Phân loại mức độ (P0-P3)
    ├── Phân công đội ứng phó
    └── Thông báo cho các bên liên quan
    │
    ▼
ỨNG PHÓ
    ├── P0: Infrastructure Maintainer + DevOps Automator + Backend Architect
    ├── P1: Agent lập trình phù hợp + DevOps Automator
    ├── P2: Agent lập trình phù hợp
    └── P3: Thêm vào backlog sprint
    │
    ▼
GIẢI QUYẾT
    ├── Bản sửa được triển khai và phát hành
    ├── Evidence Collector xác minh bản sửa
    └── Infrastructure Maintainer xác nhận ổn định
    │
    ▼
POST-MORTEM
    ├── Workflow Optimizer dẫn dắt buổi nhìn lại
    ├── Ghi lại phân tích nguyên nhân gốc
    ├── Xác định biện pháp phòng ngừa
    └── Triển khai cải tiến quy trình
```

## Vận hành tăng trưởng

### Đánh giá tăng trưởng hằng tháng (Growth Hacker dẫn dắt)

```
1. Phân tích hiệu quả kênh
   - Thu hút theo kênh (tự nhiên, trả phí, giới thiệu, mạng xã hội)
   - CAC theo kênh
   - Tỷ lệ chuyển đổi theo giai đoạn phễu
   - Xu hướng tỷ lệ LTV:CAC

2. Kết quả thí nghiệm
   - Các thử nghiệm A/B hoàn thành và kết quả
   - Kiểm chứng ý nghĩa thống kê
   - Tình trạng triển khai phương án thắng
   - Danh sách thí nghiệm mới

3. Phân tích giữ chân
   - Đường cong giữ chân theo cohort
   - Xác định nguy cơ rời bỏ
   - Kết quả chiến dịch tái tương tác
   - Chỉ số sử dụng tính năng

4. Cập nhật lộ trình tăng trưởng
   - Thí nghiệm tăng trưởng tháng tới
   - Phân bổ lại ngân sách kênh
   - Khám phá kênh mới
   - Tối ưu hệ số lan truyền
```

### Vận hành nội dung (Content Creator + Social Media Strategist)

```
Hằng tuần:
- Thực thi lịch nội dung
- Tương tác mạng xã hội
- Quản lý cộng đồng
- Theo dõi hiệu quả

Hằng tháng:
- Đánh giá hiệu quả nội dung
- Lập lịch biên tập
- Cập nhật thay đổi thuật toán nền tảng
- Tinh chỉnh chiến lược nội dung

Theo từng nền tảng:
- Twitter Engager → Tương tác hằng ngày, chuỗi tweet hằng tuần
- Instagram Curator → 3-5 bài/tuần, story hằng ngày
- TikTok Strategist → 3-5 video/tuần
- Reddit Community Builder → Tương tác chân thật hằng ngày
```

## Vận hành tài chính

### Đánh giá tài chính hằng tháng (Finance Tracker)

```
1. Phân tích doanh thu
   - Theo dõi MRR/ARR
   - Doanh thu theo phân khúc/gói
   - Doanh thu mở rộng
   - Tác động doanh thu do rời bỏ

2. Phân tích chi phí
   - Chi phí hạ tầng
   - Chi marketing theo kênh
   - Chi phí đội ngũ/nguồn lực
   - Chi phí công cụ và dịch vụ

3. Kinh tế đơn vị
   - Xu hướng CAC
   - Xu hướng LTV
   - Tỷ lệ LTV:CAC
   - Thời gian hoàn vốn

4. Dự báo
   - Dự báo doanh thu (cuốn chiếu 3 tháng)
   - Dự báo chi phí
   - Dự phóng dòng tiền
   - Phân tích chênh lệch ngân sách
```

## Vận hành tuân thủ

### Kiểm tra tuân thủ hằng tháng (Legal Compliance Checker)

```
1. Theo dõi quy định
   - Quy định mới ảnh hưởng đến sản phẩm
   - Thay đổi của quy định hiện hành
   - Hoạt động thực thi trong ngành
   - Theo dõi hạn chót tuân thủ

2. Tuân thủ quyền riêng tư
   - Xử lý yêu cầu của chủ thể dữ liệu
   - Hiệu quả quản lý đồng thuận
   - Tuân thủ chính sách lưu giữ dữ liệu
   - Tuân thủ chuyển dữ liệu xuyên biên giới

3. Tuân thủ bảo mật
   - Kết quả quét lỗ hổng
   - Tình trạng quản lý bản vá
   - Rà soát kiểm soát truy cập
   - Rà soát nhật ký sự cố

4. Sẵn sàng kiểm toán
   - Tài liệu được cập nhật
   - Tình trạng thu thập bằng chứng
   - Tỷ lệ hoàn thành đào tạo
   - Theo dõi xác nhận chính sách
```

## Phát triển chiến lược

### Đánh giá chiến lược hằng quý (Studio Producer)

```
1. Đánh giá vị thế thị trường
   - Thay đổi bối cảnh cạnh tranh (đầu vào từ Trend Researcher)
   - Diễn biến thị phần
   - Cảm nhận thương hiệu (đầu vào từ Brand Guardian)
   - Xu hướng hài lòng của khách hàng (đầu vào từ Feedback Synthesizer)

2. Chiến lược sản phẩm
   - Rà soát lộ trình tính năng
   - Đánh giá nợ kỹ thuật (đầu vào từ Tool Evaluator)
   - Cơ hội mở rộng nền tảng
   - Đánh giá quan hệ đối tác

3. Chiến lược tăng trưởng
   - Đánh giá hiệu quả kênh
   - Cơ hội thị trường mới
   - Đánh giá chiến lược giá
   - Kế hoạch mở rộng

4. Sức khỏe tổ chức
   - Hiệu suất quy trình (đầu vào từ Workflow Optimizer)
   - Chỉ số hiệu suất đội ngũ
   - Tối ưu phân bổ nguồn lực
   - Nhu cầu phát triển năng lực

Đầu ra: Đánh giá chiến lược quý → Lộ trình và ưu tiên được cập nhật
```

## Thước đo thành công của Giai đoạn 6

| Nhóm | Chỉ số | Mục tiêu | Phụ trách |
|----------|--------|--------|-------|
| **Độ tin cậy** | Uptime hệ thống | > 99.9% | Infrastructure Maintainer |
| **Độ tin cậy** | MTTR | < 30 phút | Infrastructure Maintainer |
| **Tăng trưởng** | Tăng trưởng người dùng theo tháng | > 20% | Growth Hacker |
| **Tăng trưởng** | Tỷ lệ kích hoạt | > 60% | Analytics Reporter |
| **Giữ chân** | Giữ chân ngày 7 | > 40% | Analytics Reporter |
| **Giữ chân** | Giữ chân ngày 30 | > 20% | Analytics Reporter |
| **Tài chính** | Tỷ lệ LTV:CAC | > 3:1 | Finance Tracker |
| **Tài chính** | ROI danh mục | > 25% | Studio Producer |
| **Chất lượng** | Điểm NPS | > 50 | Feedback Synthesizer |
| **Chất lượng** | Thời gian giải quyết hỗ trợ | < 4 giờ | Support Responder |
| **Tuân thủ** | Mức tuân thủ quy định | > 98% | Legal Compliance Checker |
| **Hiệu suất** | Tần suất triển khai | Nhiều lần/ngày | DevOps Automator |
| **Hiệu suất** | Cải tiến quy trình | 20%/quý | Workflow Optimizer |

---

*Giai đoạn 6 không có ngày kết thúc. Nó kéo dài chừng nào sản phẩm còn trên thị trường, với các chu kỳ cải tiến liên tục đưa sản phẩm tiến lên. Có thể kích hoạt lại pipeline NEXUS (NEXUS-Sprint hoặc NEXUS-Micro) cho các tính năng lớn mới hoặc khi chuyển hướng.*
