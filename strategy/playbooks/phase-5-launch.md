# 🚀 Playbook Giai đoạn 5 — Ra mắt và tăng trưởng

> **Thời lượng**: 2-4 tuần (T-7 đến T+14) | **Agent**: 12 | **Người giữ cổng**: Studio Producer + Analytics Reporter

---

## Mục tiêu

Phối hợp thực thi đưa ra thị trường đồng thời trên mọi kênh. Tác động tối đa khi ra mắt. Mọi agent marketing cùng hành động trong khi nhóm kỹ thuật bảo đảm sự ổn định.

## Điều kiện tiên quyết

- [ ] Đã qua cổng chất lượng Giai đoạn 4 (Reality Checker kết luận READY)
- [ ] Đã nhận Gói bàn giao Giai đoạn 4
- [ ] Kế hoạch triển khai production đã được duyệt
- [ ] Pipeline nội dung marketing sẵn sàng (từ Luồng B Giai đoạn 3)

## Dòng thời gian ra mắt

### T-7: Tuần trước ra mắt

#### Chuẩn bị nội dung và chiến dịch (song song)

```
KÍCH HOẠT Content Creator:
- Hoàn tất mọi nội dung ra mắt (bài blog, landing page, chuỗi email)
- Xếp hàng nội dung trên các nền tảng xuất bản
- Chuẩn bị mẫu trả lời cho câu hỏi dự kiến
- Lập kế hoạch nội dung thời gian thực cho ngày ra mắt

KÍCH HOẠT Social Media Strategist:
- Hoàn tất tài nguyên chiến dịch đa nền tảng
- Lên lịch nội dung nhá hàng trước ra mắt
- Điều phối hợp tác với influencer
- Chuẩn bị biến thể nội dung cho từng nền tảng

KÍCH HOẠT Growth Hacker:
- Sẵn sàng cơ chế lan truyền (mã giới thiệu, ưu đãi chia sẻ)
- Cấu hình theo dõi thử nghiệm tăng trưởng
- Thiết lập phân tích phễu
- Chuẩn bị ngân sách cho các kênh thu hút người dùng

KÍCH HOẠT App Store Optimizer (nếu là di động):
- Hoàn tất trang trên cửa hàng (tiêu đề, mô tả, từ khóa, ảnh chụp)
- Nộp ứng dụng để xét duyệt (nếu có)
- Chuẩn bị điều chỉnh ASO cho ngày ra mắt
- Cấu hình lời nhắc đánh giá trong ứng dụng
```

#### Chuẩn bị kỹ thuật (song song)

```
KÍCH HOẠT DevOps Automator:
- Chuẩn bị triển khai blue-green
- Xác minh quy trình rollback
- Cấu hình feature flag để phát hành dần
- Kiểm thử pipeline triển khai từ đầu đến cuối

KÍCH HOẠT Infrastructure Maintainer:
- Cấu hình tự động mở rộng cho gấp 10 lần lưu lượng dự kiến
- Xác minh ngưỡng giám sát và cảnh báo
- Kiểm thử quy trình khôi phục thảm họa
- Chuẩn bị runbook ứng phó sự cố

KÍCH HOẠT Project Shepherd:
- Phân phát danh sách kiểm tra ra mắt cho mọi agent
- Xác nhận mọi phụ thuộc đã được giải quyết
- Thiết lập kênh liên lạc cho ngày ra mắt
- Phổ biến kế hoạch ra mắt cho các bên liên quan
```

### T-1: Đêm trước ra mắt

```
DANH SÁCH KIỂM TRA CUỐI (Project Shepherd điều phối):

Kỹ thuật:
☐ Đã kiểm thử triển khai blue-green
☐ Đã xác minh quy trình rollback
☐ Đã cấu hình tự động mở rộng
☐ Dashboard giám sát đang hoạt động
☐ Đội ứng phó sự cố trực sẵn
☐ Đã cấu hình feature flag

Nội dung:
☐ Mọi nội dung đã xếp hàng và lên lịch
☐ Chuỗi email sẵn sàng
☐ Bài đăng mạng xã hội đã lên lịch
☐ Bài blog sẵn sàng xuất bản
☐ Đã phân phát tài liệu báo chí

Marketing:
☐ Đã kiểm thử cơ chế lan truyền
☐ Hệ thống giới thiệu hoạt động
☐ Đã xác minh theo dõi phân tích
☐ Chiến dịch quảng cáo sẵn sàng kích hoạt
☐ Kế hoạch tương tác cộng đồng sẵn sàng

Hỗ trợ:
☐ Đội hỗ trợ đã được phổ biến
☐ Đã xuất bản FAQ và tài liệu trợ giúp
☐ Đã xác nhận quy trình chuyển cấp
☐ Đang thu thập phản hồi
```

### T-0: Ngày ra mắt

#### Giờ 0: Triển khai

```
KÍCH HOẠT DevOps Automator:
1. Thực hiện triển khai blue-green lên production
2. Chạy kiểm tra sức khỏe mọi dịch vụ
3. Xác minh migration cơ sở dữ liệu hoàn tất
4. Xác nhận mọi endpoint có phản hồi
5. Chuyển lưu lượng sang bản triển khai mới
6. Theo dõi tỷ lệ lỗi trong 15 phút
7. Xác nhận: TRIỂN KHAI THÀNH CÔNG hoặc ROLLBACK

KÍCH HOẠT Infrastructure Maintainer:
1. Theo dõi mọi chỉ số hệ thống theo thời gian thực
2. Để ý lưu lượng tăng vọt và sự kiện mở rộng
3. Theo dõi tỷ lệ lỗi và thời gian phản hồi
4. Cảnh báo khi vượt ngưỡng
5. Xác nhận: HỆ THỐNG ỔN ĐỊNH
```

#### Giờ 1-2: Kích hoạt marketing

```
KÍCH HOẠT Twitter Engager:
- Đăng chuỗi tweet ra mắt
- Tương tác với phản hồi ban đầu
- Theo dõi lượt nhắc thương hiệu
- Khuếch đại phản ứng tích cực
- Tham gia trò chuyện theo thời gian thực

KÍCH HOẠT Reddit Community Builder:
- Đăng thông báo ra mắt chân thật ở các subreddit phù hợp
- Tương tác với bình luận (ưu tiên giá trị, không quảng cáo)
- Theo dõi cảm nhận của cộng đồng
- Trả lời câu hỏi kỹ thuật

KÍCH HOẠT Instagram Curator:
- Đăng nội dung hình ảnh ra mắt
- Story có demo sản phẩm
- Tương tác với người theo dõi ban đầu
- Quảng bá chéo với các kênh khác

KÍCH HOẠT TikTok Strategist:
- Đăng video ra mắt
- Theo dõi khả năng lan truyền
- Tương tác với bình luận
- Điều chỉnh nội dung theo hiệu quả ban đầu
```

#### Giờ 2-8: Theo dõi và phản hồi

```
KÍCH HOẠT Support Responder:
- Xử lý câu hỏi của người dùng
- Ghi lại vấn đề thường gặp
- Chuyển vấn đề kỹ thuật cho nhóm kỹ thuật
- Thu thập phản hồi ban đầu của người dùng

KÍCH HOẠT Analytics Reporter:
- Dashboard chỉ số thời gian thực
- Báo cáo lưu lượng và chuyển đổi theo giờ
- Theo dõi phân bổ nguồn theo kênh
- Phân tích luồng hành vi người dùng

KÍCH HOẠT Feedback Synthesizer:
- Theo dõi mọi kênh phản hồi
- Phân loại phản hồi nhận được
- Xác định vấn đề nghiêm trọng
- Xếp ưu tiên vấn đề người dùng báo cáo
```

### T+1 đến T+7: Tuần sau ra mắt

```
NHỊP HẰNG NGÀY:

Buổi sáng:
├── Analytics Reporter → Báo cáo chỉ số hằng ngày
├── Feedback Synthesizer → Tóm tắt phản hồi
├── Infrastructure Maintainer → Báo cáo sức khỏe hệ thống
└── Growth Hacker → Phân tích hiệu quả kênh

Buổi chiều:
├── Content Creator → Nội dung phản hồi theo mức đón nhận
├── Social Media Strategist → Tối ưu tương tác
├── Experiment Tracker → Kết quả thử nghiệm A/B khi ra mắt
└── Support Responder → Tóm tắt giải quyết vấn đề

Buổi tối:
├── Executive Summary Generator → Báo cáo ngắn hằng ngày cho các bên liên quan
├── Project Shepherd → Phối hợp giữa các đội
└── DevOps Automator → Triển khai hotfix (nếu cần)
```

### T+7 đến T+14: Tuần tối ưu

```
KÍCH HOẠT Growth Hacker:
- Phân tích dữ liệu thu hút người dùng tuần đầu
- Tối ưu phễu chuyển đổi dựa trên dữ liệu
- Mở rộng kênh hiệu quả, cắt kênh kém
- Tinh chỉnh cơ chế lan truyền theo dữ liệu K-factor

KÍCH HOẠT Analytics Reporter:
- Phân tích toàn diện tuần đầu
- Phân tích cohort người dùng khi ra mắt
- Phân tích đường cong giữ chân
- Chỉ số doanh thu/tương tác

KÍCH HOẠT Experiment Tracker:
- Chạy thử nghiệm A/B có hệ thống
- Thử các biến thể onboarding
- Thử giá/gói sản phẩm (nếu có)
- Thử luồng khám phá tính năng

KÍCH HOẠT Executive Summary Generator:
- Tóm tắt điều hành tuần đầu (định dạng SCQA)
- Chỉ số chính so với mục tiêu
- Khuyến nghị từ tuần 2 trở đi
- Đề xuất phân bổ lại nguồn lực
```

## Danh sách kiểm tra cổng chất lượng

| # | Tiêu chí | Nguồn bằng chứng | Trạng thái |
|---|-----------|----------------|--------|
| 1 | Triển khai thành công (không gián đoạn) | Log triển khai của DevOps Automator | ☐ |
| 2 | Hệ thống ổn định (không có P0/P1 trong 48 giờ) | Giám sát của Infrastructure Maintainer | ☐ |
| 3 | Các kênh thu hút người dùng hoạt động | Dashboard của Analytics Reporter | ☐ |
| 4 | Vòng phản hồi vận hành | Báo cáo của Feedback Synthesizer | ☐ |
| 5 | Các bên liên quan được thông tin | Đầu ra của Executive Summary Generator | ☐ |
| 6 | Bộ phận hỗ trợ vận hành | Chỉ số của Support Responder | ☐ |
| 7 | Đang theo dõi chỉ số tăng trưởng | Báo cáo kênh của Growth Hacker | ☐ |

## Quyết định qua cổng

**Hai bên ký duyệt**: Studio Producer (chiến lược) + Analytics Reporter (dữ liệu)

- **STABLE**: Sản phẩm đã ra mắt, hệ thống ổn định, đang tăng trưởng → Kích hoạt Giai đoạn 6
- **CRITICAL**: Vấn đề lớn cần nhóm kỹ thuật xử lý ngay → Chu kỳ hotfix
- **ROLLBACK**: Vấn đề căn bản → Hoàn nguyên triển khai, quay lại Giai đoạn 4

## Bàn giao sang Giai đoạn 6

```markdown
## Gói bàn giao Giai đoạn 5 → Giai đoạn 6

### Cho vận hành liên tục:
- Mức nền chỉ số ra mắt (Analytics Reporter)
- Chủ đề phản hồi người dùng (Feedback Synthesizer)
- Mức nền hiệu năng hệ thống (Infrastructure Maintainer)
- Hiệu quả kênh tăng trưởng (Growth Hacker)
- Khuôn mẫu vấn đề hỗ trợ (Support Responder)

### Cho cải tiến liên tục:
- Kết quả và bài học A/B (Experiment Tracker)
- Khuyến nghị cải tiến quy trình (Workflow Optimizer)
- Kết quả tài chính so với dự phóng (Finance Tracker)
- Tình trạng giám sát tuân thủ (Legal Compliance Checker)

### Nhịp vận hành đã thiết lập:
- Hằng ngày: Giám sát hệ thống, hỗ trợ, phân tích
- Hằng tuần: Báo cáo phân tích, tổng hợp phản hồi, lập kế hoạch sprint
- Hằng tháng: Tóm tắt điều hành, đánh giá tài chính, kiểm tra tuân thủ
- Hằng quý: Đánh giá chiến lược, tối ưu quy trình, thông tin thị trường
```

---

*Giai đoạn 5 hoàn thành khi sản phẩm đã triển khai, hệ thống ổn định hơn 48 giờ, các kênh tăng trưởng hoạt động và vòng phản hồi vận hành.*
