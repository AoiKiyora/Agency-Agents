# 🚨 Runbook: Ứng phó sự cố

> **Chế độ**: NEXUS-Micro | **Thời lượng**: Vài phút đến vài giờ | **Agent**: 3-8

---

## Kịch bản

Có thứ gì đó hỏng trong production. Người dùng bị ảnh hưởng. Tốc độ ứng phó quan trọng, nhưng làm đúng cũng quan trọng. Runbook này bao quát từ phát hiện đến post-mortem.

## Phân loại mức độ nghiêm trọng

| Mức | Định nghĩa | Ví dụ | Thời gian phản hồi |
|-------|-----------|----------|--------------|
| **P0 — Nguy cấp** | Dịch vụ sập hoàn toàn, mất dữ liệu, vi phạm bảo mật | Hỏng cơ sở dữ liệu, tấn công DDoS, lỗi hệ thống xác thực | Ngay lập tức (huy động toàn lực) |
| **P1 — Cao** | Tính năng lớn hỏng, hiệu năng suy giảm đáng kể | Không xử lý được thanh toán, tỷ lệ lỗi trên 50%, độ trễ gấp 10 lần | < 1 giờ |
| **P2 — Trung bình** | Tính năng nhỏ hỏng, có cách tạm khắc phục | Tìm kiếm không hoạt động, lỗi API không nghiêm trọng | < 4 giờ |
| **P3 — Thấp** | Vấn đề thẩm mỹ, bất tiện nhỏ | Lỗi giao diện, lỗi chính tả, trục trặc UI nhỏ | Sprint kế tiếp |

## Đội ứng phó theo mức độ

### P0 — Đội ứng phó nguy cấp
| Agent | Vai trò | Hành động |
|-------|------|--------|
| **Infrastructure Maintainer** | Chỉ huy sự cố | Đánh giá phạm vi, điều phối ứng phó |
| **DevOps Automator** | Triển khai/rollback | Thực hiện rollback nếu cần |
| **Backend Architect** | Điều tra nguyên nhân gốc | Chẩn đoán vấn đề hệ thống |
| **Frontend Developer** | Điều tra phía UI | Chẩn đoán vấn đề phía client |
| **Support Responder** | Truyền thông với người dùng | Cập nhật trang trạng thái, thông báo người dùng |
| **Executive Summary Generator** | Truyền thông với các bên liên quan | Cập nhật lãnh đạo theo thời gian thực |

### P1 — Đội ứng phó mức cao
| Agent | Vai trò |
|-------|------|
| **Infrastructure Maintainer** | Chỉ huy sự cố |
| **DevOps Automator** | Hỗ trợ triển khai |
| **Agent lập trình phù hợp** | Triển khai bản sửa |
| **Support Responder** | Truyền thông với người dùng |

### P2 — Ứng phó mức trung bình
| Agent | Vai trò |
|-------|------|
| **Agent lập trình phù hợp** | Triển khai bản sửa |
| **Evidence Collector** | Xác minh bản sửa |

### P3 — Ứng phó mức thấp
| Agent | Vai trò |
|-------|------|
| **Sprint Prioritizer** | Thêm vào backlog |

## Trình tự ứng phó sự cố

### Bước 1: Phát hiện và phân loại (0-5 phút)

```
KÍCH HOẠT: Cảnh báo từ giám sát / Báo cáo của người dùng / Agent phát hiện

Infrastructure Maintainer:
1. Xác nhận cảnh báo
2. Đánh giá phạm vi và tác động
   - Bao nhiêu người dùng bị ảnh hưởng?
   - Dịch vụ nào bị tác động?
   - Dữ liệu có gặp rủi ro không?
3. Phân loại mức độ (P0/P1/P2/P3)
4. Kích hoạt đội ứng phó phù hợp
5. Tạo kênh/chuỗi trao đổi về sự cố

Đầu ra: Phân loại sự cố + đội ứng phó được kích hoạt
```

### Bước 2: Điều tra (5-30 phút)

```
ĐIỀU TRA SONG SONG:

Infrastructure Maintainer:
├── Kiểm tra chỉ số hệ thống (CPU, bộ nhớ, mạng, đĩa)
├── Xem log lỗi
├── Kiểm tra các lần triển khai gần đây
└── Xác minh các phụ thuộc bên ngoài

Backend Architect (nếu P0/P1):
├── Kiểm tra sức khỏe cơ sở dữ liệu
├── Xem tỷ lệ lỗi API
├── Kiểm tra giao tiếp giữa các dịch vụ
└── Xác định thành phần gặp lỗi

DevOps Automator:
├── Xem lịch sử triển khai gần đây
├── Kiểm tra trạng thái pipeline CI/CD
├── Chuẩn bị rollback nếu cần
└── Xác minh trạng thái hạ tầng

Đầu ra: Xác định nguyên nhân gốc (hoặc thu hẹp đến thành phần)
```

### Bước 3: Giảm thiểu (15-60 phút)

```
CÂY QUYẾT ĐỊNH:

NẾU do lần triển khai gần đây:
  → DevOps Automator: Thực hiện rollback
  → Infrastructure Maintainer: Xác minh phục hồi
  → Evidence Collector: Xác nhận bản sửa

NẾU do vấn đề hạ tầng:
  → Infrastructure Maintainer: Mở rộng/khởi động lại/chuyển dự phòng
  → DevOps Automator: Hỗ trợ thay đổi hạ tầng
  → Xác minh phục hồi

NẾU do lỗi mã:
  → Agent lập trình phù hợp: Triển khai hotfix
  → Evidence Collector: Xác minh bản sửa
  → DevOps Automator: Phát hành hotfix
  → Infrastructure Maintainer: Theo dõi phục hồi

NẾU do phụ thuộc bên ngoài:
  → Infrastructure Maintainer: Bật phương án dự phòng/cache
  → Support Responder: Thông báo cho người dùng
  → Theo dõi bên ngoài phục hồi

TRONG SUỐT QUÁ TRÌNH:
  → Support Responder: Cập nhật trang trạng thái mỗi 15 phút
  → Executive Summary Generator: Báo cáo ngắn cho các bên liên quan (chỉ P0)
```

### Bước 4: Xác minh khắc phục (sau khi sửa)

```
Evidence Collector:
1. Xác minh bản sửa giải quyết được vấn đề
2. Chụp màn hình làm bằng chứng trạng thái hoạt động
3. Xác nhận không phát sinh vấn đề mới

Infrastructure Maintainer:
1. Xác minh mọi chỉ số đang trở lại bình thường
2. Xác nhận không có lỗi dây chuyền
3. Theo dõi trong 30 phút sau khi sửa

API Tester (nếu liên quan API):
1. Chạy kiểm thử hồi quy trên endpoint bị ảnh hưởng
2. Xác minh thời gian phản hồi đã bình thường
3. Xác nhận tỷ lệ lỗi về mức nền

Đầu ra: Xác nhận sự cố đã được giải quyết
```

### Bước 5: Post-mortem (trong vòng 48 giờ)

```
Workflow Optimizer dẫn dắt post-mortem:

1. Dựng lại dòng thời gian
   - Vấn đề xuất hiện khi nào?
   - Được phát hiện khi nào?
   - Được giải quyết khi nào?
   - Tổng thời gian ảnh hưởng đến người dùng

2. Phân tích nguyên nhân gốc
   - Cái gì đã hỏng?
   - Vì sao nó hỏng?
   - Vì sao không phát hiện sớm hơn?
   - Phân tích 5 Whys

3. Đánh giá tác động
   - Số người dùng bị ảnh hưởng
   - Tác động doanh thu
   - Tác động danh tiếng
   - Tác động dữ liệu

4. Biện pháp phòng ngừa
   - Giám sát nào có thể phát hiện sớm hơn?
   - Kiểm thử nào có thể ngăn chặn?
   - Cần thay đổi quy trình nào?
   - Cần thay đổi hạ tầng nào?

5. Việc cần làm
   - [Hành động] → [Phụ trách] → [Hạn chót]
   - [Hành động] → [Phụ trách] → [Hạn chót]
   - [Hành động] → [Phụ trách] → [Hạn chót]

Đầu ra: Báo cáo post-mortem → Sprint Prioritizer thêm tác vụ phòng ngừa vào backlog
```

## Mẫu truyền thông

### Cập nhật trang trạng thái (Support Responder)
```
[THỜI ĐIỂM] — Sự cố [TÊN DỊCH VỤ]

Trạng thái: [Đang điều tra / Đã xác định / Đang theo dõi / Đã giải quyết]
Tác động: [Mô tả ảnh hưởng đến người dùng]
Hành động hiện tại: [Chúng tôi đang làm gì]
Cập nhật kế tiếp: [Thời điểm dự kiến]
```

### Cập nhật cho lãnh đạo (Executive Summary Generator — chỉ P0)
```
TÓM TẮT SỰ CỐ — [THỜI ĐIỂM]

TÌNH HÌNH: [Dịch vụ] đang [sập/suy giảm], ảnh hưởng [N người dùng/% lưu lượng]
NGUYÊN NHÂN: [Đã biết/Đang điều tra] — [Mô tả ngắn nếu đã biết]
HÀNH ĐỘNG: [Đang làm gì] — dự kiến xong [ước lượng thời gian]
TÁC ĐỘNG: [Tác động kinh doanh — doanh thu, người dùng, danh tiếng]
CẬP NHẬT KẾ TIẾP: [Thời điểm]
```

## Ma trận chuyển cấp

| Điều kiện | Chuyển cấp đến | Hành động |
|-----------|------------|--------|
| P0 chưa giải quyết sau 30 phút | Studio Producer | Bổ sung nguồn lực, chuyển cấp đến nhà cung cấp |
| P1 chưa giải quyết sau 2 giờ | Project Shepherd | Phân bổ lại nguồn lực |
| Nghi ngờ rò rỉ dữ liệu | Legal Compliance Checker | Đánh giá nghĩa vụ thông báo theo quy định |
| Dữ liệu người dùng bị ảnh hưởng | Legal Compliance Checker + Executive Summary Generator | Thông báo theo GDPR/CCPA |
| Tác động doanh thu > $X | Finance Tracker + Studio Producer | Đánh giá tác động kinh doanh |
