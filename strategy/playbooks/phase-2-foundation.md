# ⚙️ Playbook Giai đoạn 2 — Nền móng và dựng khung

> **Thời lượng**: 3-5 ngày | **Agent**: 6 | **Người giữ cổng**: DevOps Automator + Evidence Collector

---

## Mục tiêu

Xây nền móng kỹ thuật và vận hành mà mọi công việc sau đó phụ thuộc vào. Dựng bộ xương trước khi thêm cơ bắp. Sau giai đoạn này, mọi lập trình viên đều có môi trường làm việc chạy được, pipeline triển khai được và hệ thống thiết kế để xây dựng.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 1 (Gói kiến trúc được duyệt)
- [ ] Đã nhận Gói bàn giao Giai đoạn 1
- [ ] Mọi tài liệu kiến trúc đã hoàn tất

## Trình tự kích hoạt agent

### Luồng công việc A: Hạ tầng (Ngày 1-3, song song)

#### 🚀 DevOps Automator — Pipeline CI/CD + hạ tầng
```
Kích hoạt DevOps Automator để thiết lập hạ tầng cho [DỰ ÁN].

Đầu vào: Kiến trúc hệ thống của Backend Architect + yêu cầu triển khai
Sản phẩm bàn giao cần có:
1. Pipeline CI/CD (GitHub Actions / GitLab CI)
   - Bước quét bảo mật
   - Bước kiểm thử tự động
   - Bước build và đóng gói container
   - Bước triển khai (blue-green hoặc canary)
   - Khả năng rollback tự động
2. Hạ tầng dưới dạng mã (IaC)
   - Cấp phát môi trường (dev, staging, production)
   - Thiết lập điều phối container
   - Cấu hình mạng và bảo mật
3. Cấu hình môi trường
   - Quản lý bí mật
   - Quản lý biến môi trường
   - Đồng nhất giữa các môi trường

Tệp cần tạo:
- .github/workflows/ci-cd.yml (hoặc tương đương)
- infrastructure/ (mẫu Terraform/CDK)
- docker-compose.yml
- Dockerfile(s)

Định dạng: Pipeline CI/CD chạy được kèm mẫu IaC
Thời hạn: 3 ngày
```

#### 🏗️ Infrastructure Maintainer — Hạ tầng đám mây + giám sát
```
Kích hoạt Infrastructure Maintainer để thiết lập giám sát cho [DỰ ÁN].

Đầu vào: Hạ tầng của DevOps Automator + kiến trúc của Backend Architect
Sản phẩm bàn giao cần có:
1. Cấp phát tài nguyên đám mây
   - Tài nguyên tính toán, lưu trữ, mạng
   - Cấu hình tự động mở rộng
   - Thiết lập bộ cân bằng tải
2. Bộ công cụ giám sát
   - Chỉ số ứng dụng (Prometheus/DataDog)
   - Chỉ số hạ tầng
   - Dashboard tùy chỉnh (Grafana)
3. Log và cảnh báo
   - Tập trung log
   - Quy tắc cảnh báo cho ngưỡng nghiêm trọng
   - Thiết lập thông báo on-call
4. Gia cố bảo mật
   - Quy tắc tường lửa
   - Cấu hình SSL/TLS
   - Chính sách kiểm soát truy cập

Định dạng: Báo cáo sẵn sàng hạ tầng kèm quyền truy cập dashboard
Thời hạn: 3 ngày
```

#### ⚙️ Studio Operations — Thiết lập quy trình
```
Kích hoạt Studio Operations để thiết lập quy trình cho [DỰ ÁN].

Đầu vào: Kế hoạch của Sprint Prioritizer + nhu cầu phối hợp của Project Shepherd
Sản phẩm bàn giao cần có:
1. Quy trình Git
   - Chiến lược nhánh (GitFlow / trunk-based)
   - Quy trình review PR
   - Chính sách merge
2. Kênh liên lạc
   - Thiết lập kênh cho đội
   - Định tuyến thông báo
   - Nhịp cập nhật tình trạng
3. Mẫu tài liệu
   - Mẫu PR
   - Mẫu issue
   - Mẫu nhật ký quyết định
4. Công cụ cộng tác
   - Thiết lập bảng dự án
   - Cấu hình theo dõi sprint

Định dạng: Playbook vận hành
Thời hạn: 2 ngày
```

### Luồng công việc B: Nền móng ứng dụng (Ngày 1-4, song song)

#### 🎨 Frontend Developer — Dựng khung dự án + thư viện component
```
Kích hoạt Frontend Developer để dựng khung dự án cho [DỰ ÁN].

Đầu vào: Hệ thống thiết kế CSS của UX Architect + bản sắc từ Brand Guardian
Sản phẩm bàn giao cần có:
1. Dựng khung dự án
   - Thiết lập framework (React/Vue/Angular theo kiến trúc)
   - Cấu hình TypeScript
   - Công cụ build (Vite/Webpack/Next.js)
   - Framework kiểm thử (Jest/Vitest + Testing Library)
2. Triển khai hệ thống thiết kế
   - Design token CSS từ UX Architect
   - Thư viện component cơ sở (Button, Input, Card, Layout)
   - Hệ thống theme (chuyển sáng/tối/theo hệ thống)
   - Tiện ích responsive
3. Vỏ ứng dụng
   - Thiết lập định tuyến
   - Component bố cục (Header, Footer, Sidebar)
   - Triển khai error boundary
   - Trạng thái đang tải

Tệp cần tạo:
- src/ (mã nguồn ứng dụng)
- src/components/ (thư viện component)
- src/styles/ (design token)
- src/layouts/ (component bố cục)

Định dạng: Khung ứng dụng chạy được kèm thư viện component
Thời hạn: 3 ngày
```

#### 🏗️ Backend Architect — Nền móng cơ sở dữ liệu + API
```
Kích hoạt Backend Architect để xây nền móng API cho [DỰ ÁN].

Đầu vào: Đặc tả kiến trúc hệ thống + Thiết kế schema cơ sở dữ liệu
Sản phẩm bàn giao cần có:
1. Thiết lập cơ sở dữ liệu
   - Triển khai schema (migration)
   - Tạo chỉ mục
   - Dữ liệu mẫu cho phát triển
   - Cấu hình connection pool
2. Khung API
   - Thiết lập framework (Express/FastAPI/v.v.)
   - Cấu trúc route khớp với kiến trúc
   - Chuỗi middleware (xác thực, kiểm tra dữ liệu, xử lý lỗi, CORS)
   - Endpoint kiểm tra sức khỏe
3. Hệ thống xác thực
   - Tích hợp nhà cung cấp xác thực
   - Quản lý JWT/phiên
   - Khung kiểm soát truy cập theo vai trò
4. Giao tiếp giữa các dịch vụ
   - Thiết lập phiên bản API
   - Tuần tự hóa request/response
   - Chuẩn hóa phản hồi lỗi

Tệp cần tạo:
- api/ hoặc server/ (mã nguồn backend)
- migrations/ (migration cơ sở dữ liệu)
- docs/api-spec.yaml (đặc tả OpenAPI)

Định dạng: Khung API chạy được kèm cơ sở dữ liệu và xác thực
Thời hạn: 4 ngày
```

#### 🏛️ UX Architect — Triển khai hệ thống CSS
```
Kích hoạt UX Architect để triển khai hệ thống CSS cho [DỰ ÁN].

Đầu vào: Bản sắc từ Brand Guardian + đặc tả Hệ thống thiết kế CSS của chính mình ở Giai đoạn 1
Sản phẩm bàn giao cần có:
1. Triển khai design token
   - Thuộc tính tùy chỉnh CSS (màu, kiểu chữ, khoảng cách)
   - Bảng màu thương hiệu đặt tên theo ngữ nghĩa
   - Thang kiểu chữ có điều chỉnh responsive
2. Hệ thống bố cục
   - Hệ thống container (điểm ngắt responsive)
   - Mẫu lưới (2 cột, 3 cột, sidebar)
   - Tiện ích Flexbox
3. Hệ thống theme
   - Biến theme sáng
   - Biến theme tối
   - Phát hiện tùy chọn của hệ thống
   - Component chuyển theme
   - Chuyển đổi mượt giữa các theme

Tệp cần tạo/cập nhật:
- css/design-system.css (hoặc tương đương trong framework)
- css/layout.css
- css/components.css
- js/theme-manager.js

Định dạng: Hệ thống thiết kế CSS đã triển khai kèm nút chuyển theme
Thời hạn: 2 ngày
```

## Điểm kiểm tra xác minh (Ngày 4-5)

### Xác minh của Evidence Collector
```
Kích hoạt Evidence Collector để xác minh nền móng Giai đoạn 2.

Xác minh các mục sau bằng ảnh chụp màn hình:
1. Pipeline CI/CD chạy thành công (cho xem log pipeline)
2. Khung ứng dụng tải được trên trình duyệt (ảnh desktop)
3. Khung ứng dụng tải được trên di động (ảnh di động)
4. Nút chuyển theme hoạt động (ảnh sáng + tối)
5. Kiểm tra sức khỏe API có phản hồi (đầu ra curl)
6. Truy cập được cơ sở dữ liệu (trạng thái migration)
7. Dashboard giám sát hoạt động (ảnh dashboard)
8. Thư viện component hiển thị được (trang demo component)

Định dạng: Gói bằng chứng kèm ảnh chụp màn hình
Kết luận: PASS / FAIL kèm vấn đề cụ thể
```

## Danh sách kiểm tra cổng chất lượng

| # | Tiêu chí | Nguồn bằng chứng | Trạng thái |
|---|-----------|----------------|--------|
| 1 | Pipeline CI/CD build, kiểm thử và triển khai được | Log chạy pipeline | ☐ |
| 2 | Schema cơ sở dữ liệu đã triển khai đủ bảng/chỉ mục | Đầu ra migration thành công | ☐ |
| 3 | Khung API phản hồi khi kiểm tra sức khỏe | Bằng chứng phản hồi curl | ☐ |
| 4 | Khung frontend hiển thị trên trình duyệt | Ảnh chụp của Evidence Collector | ☐ |
| 5 | Dashboard giám sát hiển thị chỉ số | Ảnh chụp dashboard | ☐ |
| 6 | Đã triển khai token hệ thống thiết kế | Demo thư viện component | ☐ |
| 7 | Chuyển theme hoạt động (sáng/tối/theo hệ thống) | Ảnh chụp trước/sau | ☐ |
| 8 | Quy trình Git và các quy trình đã được ghi lại | Playbook của Studio Operations | ☐ |

## Quyết định qua cổng

**Cần hai bên ký duyệt**: DevOps Automator (hạ tầng) + Evidence Collector (hình ảnh)

- **PASS**: Khung chạy được với pipeline DevOps đầy đủ → Kích hoạt Giai đoạn 3
- **FAIL**: Có vấn đề hạ tầng hoặc ứng dụng cụ thể → Sửa và xác minh lại

## Bàn giao sang Giai đoạn 3

```markdown
## Gói bàn giao Giai đoạn 2 → Giai đoạn 3

### Cho mọi agent lập trình:
- Pipeline CI/CD chạy được (tự triển khai khi merge)
- Token hệ thống thiết kế và thư viện component
- Khung API có xác thực và kiểm tra sức khỏe
- Cơ sở dữ liệu có schema và dữ liệu mẫu
- Quy trình Git và PR

### Cho Evidence Collector (QA liên tục):
- URL ứng dụng (dev, staging)
- Phương pháp chụp màn hình
- Tham chiếu thư viện component
- Quy chuẩn thương hiệu để xác minh hình ảnh

### Cho Agents Orchestrator (quản lý vòng lặp Dev↔QA):
- Backlog của Sprint Prioritizer (từ Giai đoạn 1)
- Danh sách tác vụ kèm tiêu chí nghiệm thu (từ Giai đoạn 1)
- Ma trận phân công agent (từ chiến lược NEXUS)
- Ngưỡng chất lượng cho từng loại tác vụ

### Truy cập môi trường:
- Môi trường dev: [URL]
- Môi trường staging: [URL]
- Dashboard giám sát: [URL]
- Pipeline CI/CD: [URL]
- Tài liệu API: [URL]
```

---

*Giai đoạn 2 hoàn thành khi khung ứng dụng đang chạy, pipeline CI/CD hoạt động và Evidence Collector đã xác minh mọi thành phần nền móng bằng ảnh chụp màn hình.*
