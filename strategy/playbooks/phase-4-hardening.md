# 🛡️ Playbook Giai đoạn 4 — Chất lượng và gia cố

> **Thời lượng**: 3-7 ngày | **Agent**: 8 | **Người giữ cổng**: Reality Checker (thẩm quyền duy nhất)

---

## Mục tiêu

Thử thách chất lượng cuối cùng. Reality Checker mặc định là "NEEDS WORK": bạn phải chứng minh mức sẵn sàng production bằng bằng chứng áp đảo. Giai đoạn này tồn tại vì bản triển khai đầu tiên thường cần 2-3 vòng chỉnh sửa, và điều đó là lành mạnh.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 3 (mọi tác vụ đã QA)
- [ ] Đã nhận Gói bàn giao Giai đoạn 3
- [ ] Mọi tính năng đã triển khai và được xác minh riêng lẻ

## Tư duy then chốt

> **Kết luận mặc định của Reality Checker là NEEDS WORK.**
> 
> Đây không phải bi quan mà là thực tế. Sẵn sàng production đòi hỏi:
> - Hành trình người dùng hoàn chỉnh chạy được từ đầu đến cuối
> - Nhất quán giữa các thiết bị (desktop, máy tính bảng, di động)
> - Hiệu năng khi chịu tải (không chỉ trường hợp lý tưởng)
> - Kiểm chứng bảo mật (không chỉ "chúng tôi đã thêm xác thực")
> - Tuân thủ đặc tả (mọi yêu cầu, không phải phần lớn)
>
> Xếp hạng B/B+ ở lần đầu là bình thường và nằm trong dự kiến.

## Trình tự kích hoạt agent

### Bước 1: Thu thập bằng chứng (Ngày 1-2, tất cả song song)

#### 📸 Evidence Collector — Bằng chứng hình ảnh toàn diện
```
Kích hoạt Evidence Collector để thu thập bằng chứng toàn hệ thống cho [DỰ ÁN].

Sản phẩm bàn giao cần có:
1. Bộ ảnh chụp màn hình đầy đủ:
   - Desktop (1920x1080) — mọi trang/màn hình
   - Máy tính bảng (768x1024) — mọi trang/màn hình
   - Di động (375x667) — mọi trang/màn hình
2. Bằng chứng tương tác:
   - Luồng điều hướng (trước/sau khi nhấp)
   - Tương tác form (trống, đã điền, đã gửi, trạng thái lỗi)
   - Tương tác modal/hộp thoại
   - Accordion/nội dung mở rộng
3. Bằng chứng theme:
   - Chế độ sáng — mọi trang
   - Chế độ tối — mọi trang
   - Phát hiện tùy chọn của hệ thống
4. Bằng chứng trạng thái lỗi:
   - Trang 404
   - Lỗi kiểm tra form
   - Xử lý lỗi mạng
   - Trạng thái trống

Định dạng: Gói bằng chứng ảnh chụp kèm test-results.json
Thời hạn: 2 ngày
```

#### 🔌 API Tester — Hồi quy API đầy đủ
```
Kích hoạt API Tester để chạy hồi quy API hoàn chỉnh cho [DỰ ÁN].

Sản phẩm bàn giao cần có:
1. Bộ hồi quy endpoint:
   - Kiểm thử mọi endpoint (GET, POST, PUT, DELETE)
   - Xác minh xác thực/phân quyền
   - Kiểm thử kiểm tra đầu vào
   - Xác minh phản hồi lỗi
2. Kiểm thử tích hợp:
   - Giao tiếp giữa các dịch vụ
   - Xác minh thao tác cơ sở dữ liệu
   - Tích hợp API bên ngoài
3. Kiểm thử trường hợp biên:
   - Hành vi giới hạn tần suất
   - Xử lý payload lớn
   - Xử lý request đồng thời
   - Xử lý đầu vào sai định dạng

Định dạng: Báo cáo kiểm thử API với đạt/không đạt cho từng endpoint
Thời hạn: 2 ngày
```

#### ⚡ Performance Benchmarker — Kiểm thử tải
```
Kích hoạt Performance Benchmarker để kiểm thử tải cho [DỰ ÁN].

Sản phẩm bàn giao cần có:
1. Kiểm thử tải ở mức gấp 10 lần lưu lượng dự kiến:
   - Phân bố thời gian phản hồi (P50, P95, P99)
   - Thông lượng khi chịu tải
   - Tỷ lệ lỗi khi chịu tải
   - Mức sử dụng tài nguyên (CPU, bộ nhớ, mạng)
2. Đo Core Web Vitals:
   - LCP (Largest Contentful Paint) < 2.5s
   - FID (First Input Delay) < 100ms
   - CLS (Cumulative Layout Shift) < 0.1
3. Hiệu năng cơ sở dữ liệu:
   - Thời gian thực thi truy vấn
   - Mức sử dụng connection pool
   - Hiệu quả của chỉ mục
4. Kết quả stress test:
   - Xác định điểm gãy
   - Hành vi suy giảm có kiểm soát
   - Thời gian phục hồi sau quá tải

Định dạng: Báo cáo chứng nhận hiệu năng
Thời hạn: 2 ngày
```

#### ⚖️ Legal Compliance Checker — Kiểm tra tuân thủ lần cuối
```
Kích hoạt Legal Compliance Checker để kiểm tra tuân thủ lần cuối cho [DỰ ÁN].

Sản phẩm bàn giao cần có:
1. Xác minh tuân thủ quyền riêng tư:
   - Độ chính xác của chính sách quyền riêng tư
   - Chức năng quản lý đồng thuận
   - Triển khai quyền của chủ thể dữ liệu
   - Triển khai đồng thuận cookie
2. Tuân thủ bảo mật:
   - Mã hóa dữ liệu (khi lưu trữ và khi truyền)
   - Bảo mật xác thực
   - Làm sạch đầu vào
   - Kiểm tra OWASP Top 10
3. Tuân thủ quy định:
   - Yêu cầu GDPR (nếu áp dụng)
   - Yêu cầu CCPA (nếu áp dụng)
   - Yêu cầu riêng của ngành
4. Tuân thủ khả năng tiếp cận:
   - Xác minh WCAG 2.1 AA
   - Tương thích trình đọc màn hình
   - Điều hướng bằng bàn phím

Định dạng: Báo cáo chứng nhận tuân thủ
Thời hạn: 2 ngày
```

### Bước 2: Phân tích (Ngày 3-4, song song, sau Bước 1)

#### 📊 Test Results Analyzer — Tổng hợp chỉ số chất lượng
```
Kích hoạt Test Results Analyzer để tổng hợp chỉ số chất lượng cho [DỰ ÁN].

Đầu vào: TẤT CẢ báo cáo Bước 1
Sản phẩm bàn giao cần có:
1. Dashboard chất lượng tổng hợp:
   - Điểm chất lượng tổng thể
   - Chia theo nhóm (hình ảnh, chức năng, hiệu năng, bảo mật, tuân thủ)
   - Phân bố mức độ nghiêm trọng
   - Phân tích xu hướng (nếu có nhiều vòng kiểm thử)
2. Xếp ưu tiên vấn đề:
   - Vấn đề nguy cấp (phải sửa trước production)
   - Vấn đề mức cao (nên sửa trước production)
   - Vấn đề trung bình (sửa trong sprint kế tiếp)
   - Vấn đề thấp (đưa vào backlog)
3. Đánh giá rủi ro:
   - Xác suất sẵn sàng production
   - Các vùng rủi ro còn lại
   - Biện pháp giảm thiểu khuyến nghị

Định dạng: Dashboard chỉ số chất lượng
Thời hạn: 1 ngày
```

#### 🔄 Workflow Optimizer — Đánh giá hiệu suất quy trình
```
Kích hoạt Workflow Optimizer để đánh giá hiệu suất quy trình cho [DỰ ÁN].

Đầu vào: Dữ liệu thực thi Giai đoạn 3 + kết quả Bước 1
Sản phẩm bàn giao cần có:
1. Phân tích hiệu suất quy trình:
   - Hiệu suất vòng lặp Dev↔QA (tỷ lệ đạt lần đầu, số lần thử lại trung bình)
   - Xác định điểm nghẽn
   - Thời gian giải quyết theo loại vấn đề
2. Khuyến nghị cải tiến:
   - Thay đổi quy trình cho vận hành Giai đoạn 6
   - Cơ hội tự động hóa
   - Đề xuất cải thiện chất lượng

Định dạng: Báo cáo khuyến nghị tối ưu
Thời hạn: 1 ngày
```

#### 🏗️ Infrastructure Maintainer — Kiểm tra sẵn sàng production
```
Kích hoạt Infrastructure Maintainer để kiểm tra sẵn sàng production cho [DỰ ÁN].

Sản phẩm bàn giao cần có:
1. Kiểm chứng môi trường production:
   - Mọi dịch vụ khỏe mạnh và có phản hồi
   - Tự động mở rộng đã cấu hình và kiểm thử
   - Đã xác minh cấu hình bộ cân bằng tải
   - Chứng chỉ SSL/TLS hợp lệ
2. Kiểm chứng giám sát:
   - Đang thu thập mọi chỉ số quan trọng
   - Quy tắc cảnh báo đã cấu hình và kiểm thử
   - Đã xác minh quyền truy cập dashboard
   - Tập trung log hoạt động
3. Kiểm chứng khôi phục thảm họa:
   - Hệ thống sao lưu hoạt động
   - Quy trình khôi phục đã ghi lại và kiểm thử
   - Đã xác minh cơ chế chuyển dự phòng
4. Kiểm chứng bảo mật:
   - Đã rà soát quy tắc tường lửa
   - Đã xác minh kiểm soát truy cập
   - Đã xác nhận quản lý bí mật
   - Quét lỗ hổng sạch

Định dạng: Báo cáo sẵn sàng hạ tầng
Thời hạn: 1 ngày
```

### Bước 3: Phán quyết cuối cùng (Ngày 5-7, tuần tự)

#### 🔍 Reality Checker — KẾT LUẬN CUỐI CÙNG
```
Kích hoạt Reality Checker để kiểm thử tích hợp lần cuối cho [DỰ ÁN].

QUY TRÌNH BẮT BUỘC — KHÔNG ĐƯỢC BỎ QUA:

Bước 1: Lệnh kiểm chứng thực tế
- Xác minh những gì thật sự đã xây (ls, grep các tính năng được tuyên bố)
- Đối chiếu tính năng được tuyên bố với đặc tả
- Chạy chụp màn hình toàn diện
- Xem lại mọi bằng chứng từ Bước 1 và Bước 2

Bước 2: Kiểm chứng chéo QA
- Xem lại kết quả của Evidence Collector
- Đối chiếu với kết quả của API Tester
- Xác minh dữ liệu của Performance Benchmarker
- Xác nhận kết quả của Legal Compliance Checker

Bước 3: Kiểm chứng hệ thống từ đầu đến cuối
- Kiểm thử hành trình người dùng HOÀN CHỈNH (không phải từng tính năng riêng lẻ)
- Xác minh hành vi responsive trên MỌI thiết bị
- Kiểm tra luồng tương tác từ đầu đến cuối
- Xem dữ liệu hiệu năng thực tế

Bước 4: Kiểm chứng đặc tả với thực tế
- Trích dẫn NGUYÊN VĂN từ đặc tả gốc
- So sánh với bằng chứng triển khai THỰC TẾ
- Ghi lại MỌI khoảng cách giữa đặc tả và thực tế
- Không giả định, chỉ dùng bằng chứng

CÁC KẾT LUẬN CÓ THỂ:
- READY: Bằng chứng áp đảo về mức sẵn sàng production (hiếm ở lần đầu)
- NEEDS WORK: Có vấn đề cụ thể kèm danh sách sửa (trong dự kiến)
- NOT READY: Vấn đề kiến trúc lớn, phải quay lại Giai đoạn 1/2

Định dạng: Báo cáo tích hợp dựa trên thực tế
Mặc định: NEEDS WORK trừ khi chứng minh được điều ngược lại
```

## Cổng chất lượng — CỔNG CUỐI CÙNG

| # | Tiêu chí | Ngưỡng | Bằng chứng cần có |
|---|-----------|-----------|-------------------|
| 1 | Hành trình người dùng hoàn chỉnh | Mọi đường đi quan trọng chạy từ đầu đến cuối | Ảnh chụp của Reality Checker |
| 2 | Nhất quán giữa các thiết bị | Desktop + máy tính bảng + di động đều hoạt động | Ảnh chụp responsive |
| 3 | Hiệu năng được chứng nhận | P95 < 200ms, LCP < 2.5s, uptime > 99.9% | Báo cáo của Performance Benchmarker |
| 4 | Bảo mật được kiểm chứng | Không có lỗ hổng nguy cấp | Quét bảo mật + báo cáo tuân thủ |
| 5 | Tuân thủ được chứng nhận | Đáp ứng mọi yêu cầu quy định | Báo cáo của Legal Compliance Checker |
| 6 | Tuân thủ đặc tả | Triển khai 100% yêu cầu đặc tả | Xác minh từng điểm |
| 7 | Hạ tầng sẵn sàng | Môi trường production được kiểm chứng | Báo cáo của Infrastructure Maintainer |

## Quyết định qua cổng

**Thẩm quyền duy nhất**: Reality Checker

### Nếu READY (chuyển sang Giai đoạn 5):
```markdown
## Gói bàn giao Giai đoạn 4 → Giai đoạn 5

### Cho đội ra mắt:
- Báo cáo chứng nhận của Reality Checker
- Chứng nhận hiệu năng
- Chứng nhận tuân thủ
- Báo cáo sẵn sàng hạ tầng
- Hạn chế đã biết (nếu có)

### Cho Growth Hacker:
- Sản phẩm sẵn sàng cho người dùng
- Danh sách tính năng cho thông điệp marketing
- Dữ liệu hiệu năng để tăng độ tin cậy

### Cho DevOps Automator:
- Đã duyệt triển khai production
- Kế hoạch triển khai blue-green
- Đã xác nhận quy trình rollback
```

### Nếu NEEDS WORK (quay lại Giai đoạn 3):
```markdown
## Gói trả lại Giai đoạn 4 → Giai đoạn 3

### Danh sách sửa (từ Reality Checker):
1. [Vấn đề nguy cấp 1]: [Mô tả + bằng chứng + hướng dẫn sửa]
2. [Vấn đề nguy cấp 2]: [Mô tả + bằng chứng + hướng dẫn sửa]
3. [Vấn đề mức cao 1]: [Mô tả + bằng chứng + hướng dẫn sửa]
...

### Quy trình:
- Vấn đề đi vào vòng lặp Dev↔QA (cơ chế Giai đoạn 3)
- Mỗi bản sửa phải đạt QA của Evidence Collector
- Khi mọi bản sửa hoàn thành → Quay lại Giai đoạn 4, Bước 3
- Reality Checker đánh giá lại với bằng chứng cập nhật

### Dự kiến: 2-3 vòng chỉnh sửa là bình thường
```

### Nếu NOT READY (quay lại Giai đoạn 1/2):
```markdown
## Gói trả lại Giai đoạn 4 → Giai đoạn 1/2

### Vấn đề kiến trúc đã xác định:
1. [Vấn đề căn bản]: [Vì sao không thể sửa ở Giai đoạn 3]
2. [Vấn đề cấu trúc]: [Cần thay đổi gì ở cấp kiến trúc]

### Hành động khuyến nghị:
- [ ] Sửa lại kiến trúc hệ thống (Giai đoạn 1)
- [ ] Xây lại nền móng (Giai đoạn 2)
- [ ] Giảm phạm vi và định nghĩa lại (Giai đoạn 1)

### Cần quyết định của Studio Producer
```

---

*Giai đoạn 4 hoàn thành khi Reality Checker đưa ra kết luận READY với bằng chứng áp đảo. NEEDS WORK là kết quả dự kiến ở lần đầu: hệ thống đang chạy được nhưng cần hoàn thiện thêm.*
