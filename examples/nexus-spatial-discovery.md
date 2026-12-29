# Nexus Spatial: Bài tập khám phá với toàn bộ Agency

> **Loại bài tập:** Khám phá sản phẩm đa agent
> **Ngày:** 5 tháng 3, 2026
> **Số agent triển khai:** 8 (song song)
> **Thời lượng:** ~10 phút theo đồng hồ thực tế
> **Mục đích:** Minh họa việc điều phối toàn bộ agency, từ phát hiện cơ hội đến lập kế hoạch toàn diện

---

## Mục lục

1. [Cơ hội](#1-cơ-hội)
2. [Kiểm chứng thị trường](#2-kiểm-chứng-thị-trường)
3. [Kiến trúc kỹ thuật](#3-kiến-trúc-kỹ-thuật)
4. [Chiến lược thương hiệu](#4-chiến-lược-thương-hiệu)
5. [Đưa ra thị trường và tăng trưởng](#5-đưa-ra-thị-trường-và-tăng-trưởng)
6. [Kế hoạch hỗ trợ khách hàng](#6-kế-hoạch-hỗ-trợ-khách-hàng)
7. [Nghiên cứu UX và định hướng thiết kế](#7-nghiên-cứu-ux-và-định-hướng-thiết-kế)
8. [Kế hoạch thực thi dự án](#8-kế-hoạch-thực-thi-dự-án)
9. [Kiến trúc giao diện không gian](#9-kiến-trúc-giao-diện-không-gian)
10. [Tổng hợp giữa các agent](#10-tổng-hợp-giữa-các-agent)

---

## 1. Cơ hội

### Cách phát hiện

Nghiên cứu web trên nhiều nguồn cho thấy ba xu hướng hội tụ:

- **Hạ tầng/điều phối AI** là nhóm phần mềm tăng trưởng nhanh nhất (thị trường điều phối AI trị giá ~$13.5B năm 2026, CAGR 22%+)
- **Điện toán không gian** (Vision Pro, WebXR) đang trưởng thành nhưng thiếu ứng dụng doanh nghiệp đột phá
- Mọi công cụ quy trình AI hiện có (LangSmith, n8n, Flowise, CrewAI) đều là **dashboard 2D phẳng**

### Ý tưởng: Nexus Spatial

Một trung tâm chỉ huy agent AI trong điện toán không gian: ứng dụng VisionOS + WebXR cung cấp trung tâm chỉ huy 3D nhập vai để điều phối, giám sát và tương tác với agent AI. Người dùng xem pipeline agent dưới dạng đồ thị nút 3D, theo dõi đầu ra thời gian thực trên các bảng không gian, xây quy trình bằng kéo thả trong không gian 3D và cộng tác trong môi trường không gian chung.

### Vì sao Agency này có vị thế đặc biệt

Agency có chuyên môn sâu về điện toán không gian (lập trình viên XR, kỹ sư VisionOS, chuyên gia Metal, kiến trúc sư giao diện) cùng đầy đủ các mảng kỹ thuật, thiết kế, marketing và vận hành. Đây là sự kết hợp hiếm có cho một sản phẩm đòi hỏi cả sự tinh thông điện toán không gian lẫn tính chặt chẽ của phần mềm doanh nghiệp.

### Nguồn

- [Profitable SaaS Ideas 2026 (273K+ Reviews)](https://bigideasdb.com/profitable-saas-micro-saas-ideas-2026)
- [2026 SaaS and AI Revolution: 20 Top Trends](https://fungies.io/the-2026-saas-and-ai-revolution-20-top-trends/)
- [Top 21 Underserved Markets 2026](https://mktclarity.com/blogs/news/list-underserved-niches)
- [Fastest Growing Products 2026 - G2](https://www.g2.com/best-software-companies/fastest-growing)
- [PwC 2026 AI Business Predictions](https://www.pwc.com/us/en/tech-effect/ai-analytics/ai-predictions.html)

---

## 2. Kiểm chứng thị trường

**Agent:** Product Trend Researcher

### Kết luận: GO CÓ ĐIỀU KIỆN -- 2D trước, không gian sau

### Quy mô thị trường

| Phân khúc | Giá trị 2026 | Tăng trưởng |
|---------|-----------|--------|
| Công cụ điều phối AI | $13.5B | 22.3% CAGR |
| Agent AI tự chủ | $8.5B | CAGR 45.8%, đạt $50.3B vào năm 2030 |
| Thực tế mở rộng (XR) | $10.64B | 40.95% CAGR |
| Điện toán không gian (nghĩa rộng) | $170-220B | Tùy theo định nghĩa |

### Bối cảnh cạnh tranh

**Điều phối agent AI (tất cả đều 2D):**

| Công cụ | Điểm mạnh | Khoảng trống UX |
|------|----------|--------|
| LangChain/LangSmith | Điều phối dựa trên đồ thị, $39/user/mo | Dashboard phẳng; đồ thị phức tạp không đọc nổi ở quy mô lớn |
| CrewAI | Hơn 100K lập trình viên, thực thi nhanh | Ưu tiên CLI, ít công cụ trực quan |
| Microsoft Agent Framework | Tích hợp doanh nghiệp | Nhúng trong cổng Azure, không có giao diện độc lập |
| n8n | Trình dựng quy trình trực quan, $20-50/mo | Khung vẽ 2D khó thể hiện quan hệ giữa các agent |
| Flowise | Luồng AI kéo thả | Chỉ hỗ trợ luồng tuyến tính, không giám sát đa agent |

**Các sản phẩm kiểu "Mission Control" (mới nổi, tất cả đều 2D):**
- cmd-deck: Bảng Kanban cho agent lập trình AI
- Supervity Agent Command Center: Khả năng quan sát cho doanh nghiệp
- OpenClaw Command Center: Quản lý đội agent
- Mission Control AI: Quản lý nhân lực tổng hợp
- Mission Control HQ: Phối hợp theo đội

**Khoảng trống:** Các sản phẩm hoặc có tính không gian nhưng không tập trung vào AI, hoặc tập trung vào AI nhưng 2D phẳng. Không sản phẩm nào nằm ở giao điểm.

### Thực tế về Vision Pro

- Lượng máy đang dùng: ~1 triệu máy trên toàn cầu (doanh số giảm 95% so với lúc ra mắt)
- Apple đã chuyển trọng tâm sang kính AR gọn nhẹ
- Chỉ có khoảng 3.000 ứng dụng dành riêng cho VisionOS
- **Hàm ý:** KHÔNG dẫn đầu bằng VisionOS. Bắt đầu với web, thêm WebXR, VisionOS gốc sau cùng.

### WebXR là chìa khóa phân phối

- Safari hỗ trợ WebXR Device API từ cuối năm 2025
- Mức sử dụng WebXR tăng 40% trong năm 2026
- WebGPU cho khả năng kết xuất gần như gốc trên trình duyệt
- Android XR hỗ trợ chuẩn WebXR và OpenXR

### Persona mục tiêu và giá

| Gói | Giá | Đối tượng |
|------|-------|--------|
| Explorer | Miễn phí | Lập trình viên, người tự xây dựng (3 agent, trình xem WebXR) |
| Pro | $99/user/month | Đội nhỏ (25 agent, cộng tác) |
| Team | $249/user/month | Đội AI tầm trung (không giới hạn agent, phân tích) |
| Enterprise | Tùy chỉnh ($2K-10K/mo) | Doanh nghiệp lớn (SSO, RBAC, on-prem, SLA) |

### Chiến lược theo giai đoạn được khuyến nghị

1. **Tháng 1-6:** Xây dashboard web 2D cao cấp với khả năng 2.5D bằng Three.js. Mục tiêu: 50 đội trả phí, $60K MRR.
2. **Tháng 6-12:** Thêm chế độ không gian WebXR tùy chọn (trên trình duyệt). Mục tiêu: 200 đội, $300K MRR.
3. **Tháng 12-18:** Chỉ làm ứng dụng VisionOS gốc nếu nhu cầu không gian được kiểm chứng. Mục tiêu: 500 đội, $1M+ MRR.

### Rủi ro chính

| Rủi ro | Mức độ |
|------|----------|
| Lượng máy Vision Pro đang dùng quá nhỏ | CAO |
| "Giải pháp không gian đi tìm vấn đề": 3D có thật sự tốt hơn 2D gấp 10 lần? | CAO |
| Định vị "mission control" đông đúc (đã có hơn 5 sản phẩm) | TRUNG BÌNH |
| Doanh nghiệp vẫn ở giai đoạn đầu áp dụng điện toán không gian | TRUNG BÌNH |
| Độ phức tạp tích hợp giữa các framework AI | TRUNG BÌNH |

### Nguồn

- [MarketsandMarkets - AI Orchestration Market](https://www.marketsandmarkets.com/Market-Reports/ai-orchestration-market-148121911.html)
- [Deloitte - AI Agent Orchestration Predictions 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/ai-agent-orchestration.html)
- [Mordor Intelligence - Extended Reality Market](https://www.mordorintelligence.com/industry-reports/extended-reality-xr-market)
- [Fintool - Vision Pro Production Halted](https://fintool.com/news/apple-vision-pro-production-halt)
- [MadXR - WebXR Browser-Based Experiences 2026](https://www.madxr.io/webxr-browser-immersive-experiences-2026.html)

---

## 3. Kiến trúc kỹ thuật

**Agent:** Backend Architect

### Tổng quan hệ thống

Kiến trúc 8 dịch vụ với ranh giới sở hữu rõ ràng, thiết kế để mở rộng theo chiều ngang và tích hợp AI không phụ thuộc nhà cung cấp.

```
+------------------------------------------------------------------+
|                     CLIENT TIER                                   |
|  VisionOS Native (Swift/RealityKit)  |  WebXR (React Three Fiber) |
+------------------------------------------------------------------+
                              |
+-----------------------------v------------------------------------+
|                      API GATEWAY (Kong / AWS API GW)              |
|  Rate limiting | JWT validation | WebSocket upgrade | TLS        |
+------------------------------------------------------------------+
                              |
+------------------------------------------------------------------+
|                      SERVICE TIER                                 |
|  Auth | Workspace | Workflow | Orchestration (Rust) |             |
|  Collaboration (Yjs CRDT) | Streaming (WS) | Plugin | Billing    |
+------------------------------------------------------------------+
                              |
+------------------------------------------------------------------+
|                      DATA TIER                                    |
|  PostgreSQL 16 | Redis 7 Cluster | S3 | ClickHouse | NATS        |
+------------------------------------------------------------------+
                              |
+------------------------------------------------------------------+
|                    AI PROVIDER TIER                                |
|  OpenAI | Anthropic | Google | Local Models | Custom Plugins      |
+------------------------------------------------------------------+
```

### Bộ công nghệ

| Thành phần | Công nghệ | Lý do |
|-----------|------------|-----------|
| Engine điều phối | **Rust** | Lập lịch dưới 1 ms, không dừng do GC, an toàn bộ nhớ khi cô lập agent |
| Dịch vụ API | TypeScript / NestJS | Tốc độ phát triển cho các dịch vụ nặng về CRUD |
| Client VisionOS | Swift 6, SwiftUI, RealityKit | Điện toán không gian hạng nhất với Liquid Glass |
| Client WebXR | TypeScript, React Three Fiber | WebXR cấp production với mô hình component của React |
| Message broker | NATS JetStream | Gọn nhẹ, phân phối đúng một lần, đơn giản hơn Kafka |
| Cộng tác | Yjs (CRDT) + WebRTC | Chỉnh sửa đồ thị 3D đồng thời không xung đột |
| Cơ sở dữ liệu chính | PostgreSQL 16 | JSONB cho cấu hình linh hoạt, Row-Level Security để cô lập tenant |

### Mô hình dữ liệu cốt lõi

14 bảng gồm:
- **Danh tính và truy cập:** users, workspaces, team_memberships, api_keys
- **Quy trình:** workflows, workflow_versions, nodes, edges
- **Lượt thực thi:** executions, execution_steps, step_output_chunks
- **Cộng tác:** collaboration_sessions, session_participants
- **Thông tin xác thực:** provider_credentials (mã hóa AES-256-GCM)
- **Thanh toán:** subscriptions, usage_records
- **Kiểm toán:** audit_log (chỉ ghi thêm)

### Danh mục loại nút

```
Các loại nút tích hợp sẵn:
  ai_agent          -- Gọi nhà cung cấp AI bằng một prompt
  prompt_template   -- Kết xuất mẫu với các biến
  conditional       -- Định tuyến theo biểu thức
  transform         -- Đoạn mã chạy cô lập (JS/Python)
  input / output    -- Điểm vào/ra của quy trình
  human_review      -- Tạm dừng chờ con người duyệt
  loop              -- Lặp lại đồ thị con
  parallel_split    -- Tách thành nhiều nhánh
  parallel_join     -- Chờ các nhánh
  webhook_trigger   -- Kích hoạt HTTP từ bên ngoài
  delay             -- Tạm dừng theo thời gian
```

### Kênh WebSocket

Truyền dữ liệu thời gian thực qua WSS với:
- Số thứ tự theo từng kênh để bảo đảm trật tự
- Phát hiện khoảng trống kèm yêu cầu phát lại
- Khôi phục từ snapshot khi chậm hơn 1000 sự kiện
- Điều tiết phía client cho thiết bị cấu hình thấp

### Kiến trúc bảo mật

| Lớp | Cơ chế |
|-------|-----------|
| Xác thực người dùng | OAuth 2.0 (GitHub, Google, Apple) + email/mật khẩu + TOTP MFA tùy chọn |
| API key | Băm SHA-256, giới hạn phạm vi, thời hạn tùy chọn |
| Giữa các dịch vụ | mTLS qua service mesh |
| Xác thực WebSocket | Vé dùng một lần, hết hạn sau 30 giây |
| Lưu trữ thông tin xác thực | Mã hóa phong bì (AES-256-GCM + AWS KMS) |
| Cô lập mã | microVM gVisor/Firecracker (không mạng, 256MB RAM, 30s CPU) |
| Cô lập tenant | PostgreSQL Row-Level Security + chính sách S3 IAM + phân phạm vi subject NATS |

### Mục tiêu mở rộng

| Chỉ số | Năm 1 | Năm 2 |
|--------|--------|--------|
| Lượt thực thi agent đồng thời | 5,000 | 50,000 |
| Kết nối WebSocket | 10,000 | 100,000 |
| Độ trễ API P95 | < 150ms | < 100ms |
| Độ trễ sự kiện WS P95 | < 80ms | < 50ms |

### Các giai đoạn MVP

1. **Tuần 1-6:** Trình soạn thảo web 2D, thực thi tuần tự, adapter OpenAI + Anthropic
2. **Tuần 7-12:** Chế độ 3D WebXR, thực thi song song, theo dõi tay, RBAC
3. **Tuần 13-20:** Cộng tác nhiều người dùng, VisionOS gốc, thanh toán
4. **Tuần 21-30:** SSO doanh nghiệp, SDK plugin, SOC 2, gia cố khả năng mở rộng

---

## 4. Chiến lược thương hiệu

**Agent:** Brand Guardian

### Định vị

**Tạo ra ngành hàng thay vì cạnh tranh trong ngành hàng.** Nexus Spatial định nghĩa một ngành hàng mới, **Spatial AI Operations (SpatialAIOps)**, thay vì giành chỗ trong mảng dashboard quan sát AI đông đúc.

**Tuyên bố định vị:** Dành cho các đội kỹ thuật quản lý quy trình agent AI phức tạp, Nexus Spatial là trung tâm chỉ huy 3D nhập vai mang lại nhận thức không gian về việc điều phối agent. Khác với dashboard 2D phẳng, điện toán không gian biến việc giám sát từ đọc dashboard thành sống bên trong hạ tầng của bạn.

### Kiểm chứng tên gọi

"Nexus Spatial" được **đánh giá là tên mạnh:**
- "Nexus" gắn với khung điều phối NEXUS (Network of EXperts, Unified in Strategy)
- Bản thân "Nexus" có nghĩa là "điểm kết nối trung tâm", rất hợp với một trung tâm chỉ huy
- "Spatial" là thuật ngữ chuẩn mà Apple và cả ngành đã phổ biến
- Cân bằng về ngữ âm: ba âm tiết, rồi hai âm tiết
- **Việc cần làm:** Tra cứu nhãn hiệu ở các nhóm Nice 9, 42 và 38

### Tính cách thương hiệu: Người chỉ huy

| Đặc điểm | Thể hiện | Tránh |
|-------|------------|--------|
| **Uy tín** | Rõ ràng, trực tiếp, chính xác về kỹ thuật | Thổi phồng, từ ngữ tuyệt đối, tương lai mơ hồ |
| **Điềm tĩnh** | Thiết kế gọn gàng, nhịp độ chừng mực, khoảng trắng | Gấp gáp chỉ để gấp gáp, hỗn loạn |
| **Tiên phong** | Tự hào kín đáo, nhắc nhẹ đến mô hình mới | "Cách mạng", "thay đổi cuộc chơi" |
| **Chính xác** | Thông số chính xác, số liệu thật, yêu cầu trung thực | Khẳng định mơ hồ, từ sáo rỗng marketing |
| **Dễ gần** | Ngôn ngữ tương tác tự nhiên, ẩn dụ không gian | Trịch thượng, gây khó cho người mới |

### Khẩu hiệu (đã xếp hạng)

1. **"Mission Control for the Agent Era"** (Trung tâm điều khiển cho kỷ nguyên agent) -- KHUYẾN NGHỊ LÀM KHẨU HIỆU CHÍNH
2. "See Your Agents in Space" (Nhìn agent của bạn trong không gian)
3. "Orchestrate in Three Dimensions" (Điều phối trong ba chiều)
4. "Where AI Operations Become Spatial" (Nơi vận hành AI có chiều không gian)
5. "Command Center. Reimagined in Space." (Trung tâm chỉ huy, hình dung lại trong không gian)
6. "The Dimension Your Dashboards Are Missing" (Chiều mà dashboard của bạn còn thiếu)
7. "AI Agents Deserve More Than Flat Screens" (Agent AI xứng đáng hơn màn hình phẳng)

### Hệ màu

| Màu | Hex | Cách dùng |
|-------|-----|-------|
| Deep Space Indigo | `#1B1F3B` | Nền tối cơ sở, hình nền |
| Nexus Blue | `#4A7BF7` | Màu thương hiệu đặc trưng, hành động chính |
| Signal Cyan | `#00D4FF` | Điểm nhấn không gian, kết nối dữ liệu |
| Command Green | `#00E676` | Hệ thống khỏe mạnh, thành công |
| Alert Amber | `#FFB300` | Cảnh báo, cần chú ý |
| Critical Red | `#FF3D71` | Lỗi, sự cố |

Tỷ lệ sử dụng: Deep Space Indigo 60%, Nexus Blue 25%, Signal Cyan 10%, màu ngữ nghĩa 5%.

### Kiểu chữ

- **Chính:** Inter (giao diện, nội dung, nhãn)
- **Đơn cách:** JetBrains Mono (mã, log, đầu ra agent)
- **Hiển thị:** Space Grotesk (chỉ cho tiêu đề marketing)

### Ý tưởng logo

Ba hướng để khám phá:

1. **The Spatial Nexus Mark** -- Các đường hội tụ tại một nút trung tâm phát sáng với chiều sâu phối cảnh tinh tế
2. **The Dimensional Window** -- Khung nhìn cách điệu với các đường phối cảnh tạo cảm giác nhìn vào không gian 3D
3. **The Orbital Array** -- Các vòng quỹ đạo quanh một điểm trung tâm gợi hình ảnh các agent phối hợp chuyển động

### Giá trị thương hiệu

- **Trung thực không gian** -- Thể hiện đúng trạng thái hệ thống, không tô vẽ cho đẹp
- **Trọng lượng vận hành** -- Xây cho production, không phải để demo
- **Rộng mở về chiều** -- WebXR giúp mọi người đều tiếp cận được giá trị không gian
- **Điềm tĩnh trước phức tạp** -- Hệ thống càng phức tạp, giao diện càng điềm tĩnh

### Design token

```css
:root {
  --nxs-deep-space:       #1B1F3B;
  --nxs-blue:             #4A7BF7;
  --nxs-cyan:             #00D4FF;
  --nxs-green:            #00E676;
  --nxs-amber:            #FFB300;
  --nxs-red:              #FF3D71;
  --nxs-void:             #0A0E1A;
  --nxs-slate-900:        #141829;
  --nxs-slate-700:        #2A2F45;
  --nxs-slate-500:        #4A5068;
  --nxs-slate-300:        #8B92A8;
  --nxs-slate-100:        #C8CCE0;
  --nxs-cloud:            #E8EBF5;
  --nxs-white:            #F8F9FC;
  --nxs-font-primary:     'Inter', sans-serif;
  --nxs-font-mono:        'JetBrains Mono', monospace;
  --nxs-font-display:     'Space Grotesk', sans-serif;
}
```

---

## 5. Đưa ra thị trường và tăng trưởng

**Agent:** Growth Hacker

### Chỉ số Bắc Đẩu

**Weekly Active Pipelines (WAP)** -- số pipeline agent duy nhất có ít nhất một tương tác không gian trong 7 ngày qua. Chỉ số này phản ánh cả việc tạo mới lẫn tương tác, tương quan với giá trị và khó bị thao túng.

### Giá

| Gói | Theo năm | Theo tháng | Đối tượng |
|------|--------|---------|--------|
| Explorer | Miễn phí | Miễn phí | 3 pipeline, xem trước WebXR, cộng đồng |
| Pro | $29/user/mo | $39/user/mo | Không giới hạn pipeline, VisionOS, lịch sử 30 ngày |
| Team | $59/user/mo | $79/user/mo | Cộng tác, RBAC, SSO, lịch sử 90 ngày |
| Enterprise | Tùy chỉnh (~$150+) | Tùy chỉnh | Hạ tầng riêng, SLA, tùy chọn on-prem |

Chiến lược: dùng thử ngược 14 ngày (tính năng Pro, sau đó hạ xuống gói Miễn phí). Mục tiêu chuyển đổi từ miễn phí sang trả phí 5-8%.

### GTM 3 giai đoạn

**Giai đoạn 1: Nhà sáng lập trực tiếp bán hàng (Tháng 1-3)**
- Đối tượng: Kỹ sư AI tại startup dùng LangChain/CrewAI và sở hữu Vision Pro
- Chiến thuật: Nhắn riêng 200 kỹ sư AI có tiếng, bài build-in-public hằng tuần, clip demo 30 giây
- Kênh: X/Twitter, LinkedIn, các máy chủ Discord về AI, Reddit

**Giai đoạn 2: Cộng đồng lập trình viên (Tháng 4-6)**
- Ra mắt trên Product Hunt (dành cho giai đoạn này, không phải Giai đoạn 1)
- Show HN trên Hacker News, bài viết trên Dev.to, thuyết trình hội nghị
- Thông báo tích hợp với các framework AI phổ biến

**Giai đoạn 3: Doanh nghiệp (Tháng 7-12)**
- Pipeline giới thiệu doanh nghiệp của Apple, chiến dịch ABM trên LinkedIn
- Case study doanh nghiệp, trao đổi với nhà phân tích (Gartner, Forrester)
- Tuyển AE doanh nghiệp đầu tiên, tuân thủ SOC 2

### Vòng lặp tăng trưởng

1. **Vòng lặp demo gây ấn tượng** -- Demo không gian vốn dễ chia sẻ. Nút "Share Spatial Preview" một chạm tạo liên kết WebXR hoặc video. Mục tiêu K = 0.3-0.5.
2. **Chợ mẫu** -- Người dùng thành thạo xuất bản mẫu pipeline, tìm được qua tìm kiếm, kéo về đăng ký mới.
3. **Mở rộng số chỗ nhờ cộng tác** -- Một kỹ sư dùng, chia sẻ với đồng đội, cả đội nâng lên gói trả phí (theo cách của Slack/Figma).
4. **Khám phá nhờ tích hợp** -- Có mặt trong danh mục đối tác của LangChain, n8n, OpenAI/Anthropic.

### Chiến lược mã nguồn mở

**Mã nguồn mở (Apache 2.0):**
- `nexus-spatial-sdk` -- SDK TypeScript/Python để kết nối các framework agent
- `nexus-webxr-components` -- Thư viện component React Three Fiber cho pipeline 3D
- `nexus-agent-schemas` -- Schema chuẩn hóa để biểu diễn pipeline agent trong 3D

**Giữ độc quyền:** Ứng dụng VisionOS gốc, engine cộng tác, tính năng doanh nghiệp, hạ tầng lưu trữ.

### Mục tiêu doanh thu

| Chỉ số | Tháng 6 | Tháng 12 |
|--------|---------|----------|
| MRR | $8K-15K | $50K-80K |
| Tài khoản miễn phí | 5,000 | 15,000 |
| Chỗ trả phí | 300 | 1,200 |
| Thành viên Discord | 2,000 | 5,000 |
| Sao GitHub (SDK) | 500 | 2,000 |

### Ngân sách $50K đầu tiên

| Hạng mục | Số tiền | % |
|----------|--------|---|
| Sản xuất nội dung | $12,000 | 24% |
| Quan hệ lập trình viên | $10,000 | 20% |
| Thử nghiệm quảng cáo trả phí | $8,000 | 16% |
| Cộng đồng và công cụ | $5,000 | 10% |
| Product Hunt và ra mắt | $3,000 | 6% |
| Bảo trì mã nguồn mở | $3,000 | 6% |
| PR và tiếp cận | $4,000 | 8% |
| Quan hệ đối tác | $2,000 | 4% |
| Dự phòng | $3,000 | 6% |

### Đối tác chính

- **Bậc 1 (Thiết yếu):** Anthropic, OpenAI -- tích hợp API hạng nhất, có mặt trong chương trình đối tác
- **Bậc 2 (Mở rộng người dùng):** LangChain, CrewAI, n8n -- tích hợp framework, giao thoa cộng đồng
- **Bậc 3 (Nền tảng):** Apple -- bộ kit lập trình viên Vision Pro, được giới thiệu trên App Store, WWDC
- **Bậc 4 (Hệ sinh thái):** GitHub, Hugging Face, Docker -- tích hợp nền tảng lập trình viên

### Nguồn

- [AI Orchestration Market Size - MarketsandMarkets](https://www.marketsandmarkets.com/Market-Reports/ai-orchestration-market-148121911.html)
- [Spatial Computing Market - Precedence Research](https://www.precedenceresearch.com/spatial-computing-market)
- [How to Price AI Products - Aakash Gupta](https://www.news.aakashg.com/p/how-to-price-ai-products)
- [Product Hunt Launch Guide 2026](https://calmops.com/indie-hackers/product-hunt-launch-guide/)

---

## 6. Kế hoạch hỗ trợ khách hàng

**Agent:** Support Responder

### Cấu trúc các bậc hỗ trợ

| Thuộc tính | Explorer (Miễn phí) | Builder (Pro) | Command (Doanh nghiệp) |
|-----------|-----------------|---------------|---------------------|
| SLA phản hồi đầu tiên | Cố gắng tối đa (48 giờ) | 4 giờ (giờ hành chính) | 30 phút (P1), 2 giờ (P2) |
| SLA giải quyết | 5 ngày làm việc | 24 giờ (P1/P2), 72 giờ (P3) | 4 giờ (P1), 12 giờ (P2) |
| Kênh | Cộng đồng, KB, trợ lý AI | + Chat trực tiếp, email, video (2 lần/tháng) | + Slack riêng, CSE phụ trách riêng, 24/7 |
| Phạm vi | Câu hỏi chung, tài liệu | Khắc phục sự cố kỹ thuật, tích hợp | Tích hợp đầy đủ, thiết kế riêng, tuân thủ |

### Định nghĩa mức ưu tiên

- **P1 Nguy cấp:** Điều phối ngừng hoạt động, nguy cơ mất dữ liệu, vi phạm bảo mật
- **P2 Cao:** Tính năng lớn suy giảm, có cách tạm khắc phục
- **P3 Trung bình:** Vấn đề không gây chặn, trục trặc nhỏ
- **P4 Thấp:** Yêu cầu tính năng, vấn đề thẩm mỹ

### The Nexus Guide: Hỗ trợ bằng AI ngay trong sản phẩm

Quyết định thiết kế nổi bật: agent hỗ trợ hiện diện như một nút nhìn thấy được **bên trong không gian làm việc của người dùng**. Agent này có đầy đủ ngữ cảnh về bố cục, các agent đang hoạt động và lỗi gần đây của người dùng.

**Khả năng:**
- Hỏi đáp về tính năng bằng ngôn ngữ tự nhiên
- Chẩn đoán agent theo thời gian thực ("Vì sao Agent X chậm?")
- Gợi ý cấu hình ("Cấu trúc liên kết của bạn sẽ chạy tốt hơn ở dạng mesh")
- Hướng dẫn khắc phục sự cố từng bước trong không gian
- Tạo ticket tự động đính kèm ngữ cảnh

**Tự phục hồi:**

| Kịch bản | Phát hiện | Tự giải quyết |
|----------|-----------|-----------------|
| Agent lặp vô hạn | CPU/token tăng vọt | Dừng và khởi động lại với cấu hình tốt gần nhất |
| Tụt khung hình | FPS dưới ngưỡng | Giảm độ chi tiết hình ảnh, gợi ý đóng bớt bảng |
| Thông tin xác thực hết hạn | Phản hồi API 401 | Nhắc xác thực lại, tạm dừng agent an toàn |
| Hết thời gian chờ giao tiếp | Độ trễ tăng vọt | Chuyển thông điệp qua đường khác |

### Luồng onboarding

Onboarding thích ứng theo hồ sơ người dùng:

| Kinh nghiệm AI | Kinh nghiệm không gian | Lộ trình |
|---------------|-------------------|------|
| Thấp | Thấp | Hướng dẫn đầy đủ (20 phút) |
| Cao | Thấp | Tập trung vào không gian (12 phút) |
| Thấp | Cao | Tập trung vào agent (12 phút) |
| Cao | Cao | Thiết lập nhanh (5 phút) |

Bước đầu tiên quan trọng: hiệu chỉnh không gian 60 giây (theo dõi tay, ánh nhìn, kiểm tra độ thoải mái) trước mọi tương tác với sản phẩm.

**Cột mốc kích hoạt** (người dùng được coi là "đã onboard" khi họ đã):
- Tạo ít nhất một agent tùy chỉnh
- Kết nối hai agent trở lên trong một cấu trúc liên kết
- Neo ít nhất một dashboard giám sát
- Quay lại ở phiên thứ ba

### Xây dựng đội ngũ

| Giai đoạn | Nhân sự | Vai trò |
|-------|-----------|-------|
| Tháng 0-6 | 4 | Trưởng bộ phận CX, 2 kỹ sư hỗ trợ, chuyên viên viết tài liệu kỹ thuật |
| Tháng 6-12 | 8 | + 2 kỹ sư hỗ trợ, CSE, quản lý cộng đồng, chuyên viên phân tích vận hành |
| Tháng 12-24 | 16 | + 4 kỹ sư (24/7), chuyên gia không gian, chuyên gia tích hợp, quản lý KB, quản lý kỹ thuật |

### Cộng đồng: Ưu tiên Discord

```
NEXUS SPATIAL DISCORD
  THÔNG TIN: #announcements, #changelog, #status
  HỖ TRỢ: #help-getting-started, #help-agents, #help-spatial
  THẢO LUẬN: #general, #show-your-workspace, #feature-requests
  NỀN TẢNG: #visionos, #webxr, #api-and-sdk
  SỰ KIỆN: office-hours (thoại hằng tuần), community-demos (hằng tháng)
  THÀNH VIÊN PRO: #pro-lounge, #beta-testing
  DOANH NGHIỆP: kênh riêng cho từng khách hàng
```

**Chương trình đại sứ ("Nexus Navigators"):** 5-10 người dùng thành thạo ban đầu với huy hiệu Navigator, Slack trực tiếp với đội sản phẩm, gói Pro miễn phí, dùng sớm tính năng mới và hội nghị thường niên.

---

## 7. Nghiên cứu UX và định hướng thiết kế

**Agent:** UX Researcher

### Persona người dùng

**Maya Chen -- Kỹ sư nền tảng AI (32 tuổi, San Francisco)**
- Quản lý 15-30 quy trình agent đang hoạt động, dùng n8n + LangSmith
- Dành 40% thời gian gỡ lỗi agent bằng cách đọc log
- Hoài nghi điện toán không gian: "Nó thật sự nhanh hơn, hay chỉ ngầu hơn?"
- Nhu cầu chính: Giảm thời gian chẩn đoán trung bình từ 45 phút xuống dưới 10 phút

**David Okoro -- Quản lý sản phẩm kỹ thuật (38 tuổi, London)**
- Rà soát và phê duyệt thiết kế quy trình agent, trình bày với ban điều hành
- Không thể đóng góp thực chất khi rà soát quy trình vì công cụ đòi hỏi hiểu biết ở mức mã nguồn
- Nhu cầu chính: Hiểu và truyền đạt kiến trúc agent mà không cần đọc mã

**Dr. Amara Osei -- Nhà khoa học nghiên cứu (45 tuổi, Zurich)**
- Thiết kế quy trình nghiên cứu đa agent với so sánh A/B
- Có 12 biến thể của cùng một pipeline mà không có cách tốt để so sánh
- Nhu cầu chính: So sánh cạnh nhau các biến thể pipeline trong không gian 3D

**Jordan Rivera -- Chuyên gia công nghệ sáng tạo (27 tuổi, Austin)**
- Dùng Vision Pro hằng ngày, xây các tác phẩm sắp đặt nghệ thuật dùng AI
- Muốn công cụ cho cảm giác như nhạc cụ, không phải dashboard
- Nhu cầu chính: Xây quy trình agent nhanh với phản hồi không gian tức thì

### Phát hiện chính: Gỡ lỗi là trường hợp sử dụng đột phá

Lớp phủ không gian của vết thực thi lên cấu trúc quy trình giải quyết một nỗi đau có thật, đo lường được mà không công cụ 2D nào xử lý tốt. Quy trình này nên nhận được đầu tư thiết kế và kỹ thuật nhiều nhất.

### Insight thiết kế quan trọng

Không gian tạo giá trị cho tác vụ **cấu trúc** (đặt, kết nối, sắp xếp lại nút) nhưng gây cản trở cho tác vụ **tham số** (nhập văn bản, cấu hình). Giao diện phải hòa trộn liền mạch chế độ không gian và 2D: các bảng 2D được neo vào vị trí không gian.

### 7 nguyên tắc thiết kế

1. **Không gian phải xứng đáng với chỗ của nó** -- Nếu 2D rõ hơn thì dùng 2D. Mỗi lần rà soát nên hỏi: "Nếu làm phẳng thì có tốt hơn không?"
2. **Nhìn lướt trước khi xem kỹ** -- Thông tin quan trọng nhận ra được trong dưới 2 giây qua màu, kích thước, chuyển động, vị trí
3. **Rảnh tay là mức cơ sở** -- Ánh nhìn + giọng nói bao phủ mọi thao tác đọc/điều hướng; tay tăng độ chính xác nhưng không bắt buộc
4. **Tôn trọng thói quen nhận thức** -- Mở rộng mô hình tư duy 2D (luồng trái sang phải), không thay thế; trục z thêm phân lớp
5. **Độ phức tạp không gian tăng dần** -- Người mới bắt đầu gần như 2D; khả năng không gian lộ dần khi họ tự tin hơn
6. **Ẩn dụ vật lý, khả năng số** -- Nút được "nhấc lên" (vật lý) nhưng cũng nhân bản và quản lý phiên bản được (số)
7. **Yên lặng là một tính năng** -- Hệ thống khỏe mạnh cho cảm giác yên bình; màu và chuyển động báo hiệu lệch khỏi bình thường

### Mô hình điều hướng: Thu phóng ngữ nghĩa 4 cấp

| Cấp | Những gì bạn thấy |
|-------|-------------|
| Fleet View | Mọi quy trình dưới dạng khối trừu tượng, mã hóa màu theo trạng thái |
| Workflow View | Đồ thị nút với nhãn và kết nối |
| Node View | Cấu hình mở rộng, I/O gần đây, chỉ số trạng thái |
| Trace View | Vết thực thi đầy đủ kèm kiểm tra dữ liệu |

### Tóm tắt UX cạnh tranh

| Khả năng | n8n | Flowise | LangSmith | Langflow | Mục tiêu của Nexus Spatial |
|-----------|-----|---------|-----------|----------|---------------------|
| Xây quy trình trực quan | A | B+ | N/A | A | A+ (không gian) |
| Gỡ lỗi/theo vết | C+ | C | A | B | A+ (lớp phủ không gian) |
| Giám sát | B | C | A | B | A (đội agent trong không gian) |
| Cộng tác | D | D | C | D | A (cùng hiện diện trong không gian) |
| Mở rộng với quy trình lớn | C | C | B | C | A (không gian 3D) |

### Yêu cầu về khả năng tiếp cận

- Mọi tương tác đều thực hiện được qua ít nhất hai phương thức
- Không truyền đạt thông tin chỉ bằng màu
- Chế độ tương phản cao, giảm chuyển động, làm phẳng chiều sâu
- Tương thích trình đọc màn hình với mô tả phần tử không gian
- Cảnh báo thời lượng phiên mỗi 20-30 phút
- Mọi tác vụ cốt lõi hoàn thành được khi ngồi, bằng một tay, trong hình nón chuyển động 30 độ

### Kế hoạch nghiên cứu (16 tuần)

| Giai đoạn | Tuần | Nghiên cứu |
|-------|-------|---------|
| Nền tảng | 1-4 | Phỏng vấn mô hình tư duy (15-20 người tham gia), phân tích tác vụ đối thủ |
| Kiểm chứng ý tưởng | 5-8 | Thử nghiệm nguyên mẫu không gian kiểu Wizard-of-Oz, phân loại thẻ 3D cho IA |
| Kiểm thử khả dụng | 9-14 | Trải nghiệm lần đầu (20 người dùng), nghiên cứu nhật ký dọc 4 tuần, thử nghiệm cộng tác theo cặp |
| Kiểm tra khả năng tiếp cận | 12-16 | Đánh giá heuristic của chuyên gia, thử nghiệm với người khuyết tật |

---

## 8. Kế hoạch thực thi dự án

**Agent:** Project Shepherd

### Dòng thời gian: 35 tuần (9 tháng 3 -- 6 tháng 11, 2026)

| Giai đoạn | Tuần | Thời lượng | Mục tiêu |
|-------|-------|----------|------|
| Khám phá và nghiên cứu | W1-3 | 3 tuần | Kiểm chứng tính khả thi, xác định phạm vi |
| Nền móng | W4-9 | 6 tuần | Hạ tầng cốt lõi, vỏ ứng dụng cho cả hai nền tảng, hệ thống thiết kế |
| Xây MVP | W10-19 | 10 tuần | Trung tâm chỉ huy agent một người dùng có điều phối |
| Beta | W20-27 | 8 tuần | Cộng tác, hoàn thiện, gia cố, 50-100 người dùng beta |
| Ra mắt | W28-31 | 4 tuần | Ra mắt trên App Store + web, đẩy mạnh marketing |
| Mở rộng | W32-35+ | Liên tục | Chợ plugin, tính năng nâng cao, tăng trưởng |

### Cột mốc quan trọng: Tuần 12 (29 tháng 5)

**Lần đầu chạy quy trình từ đầu đến cuối.** Người dùng tạo và chạy một quy trình agent 3 nút trong 3D. Đây là lúc sản phẩm chứng minh giá trị cốt lõi. Nếu mốc này trễ, mọi thứ phía sau đều dịch chuyển.

### 6 sprint đầu tiên (65 ticket)

**Sprint 1 (9-20/3):** Kiểm tra SDK VisionOS, ma trận tương thích WebXR, tính khả thi của engine điều phối, phỏng vấn các bên liên quan, nguyên mẫu dùng một lần cho cả hai nền tảng.

**Sprint 2 (23/3 - 3/4):** Hồ sơ quyết định kiến trúc, chốt phạm vi MVP bằng MoSCoW, PRD v1.0, nghiên cứu mẫu giao diện không gian, xác định mô hình tương tác, khởi động hệ thống thiết kế.

**Sprint 3 (6-17/4):** Thiết lập monorepo, dịch vụ xác thực (OAuth2), schema cơ sở dữ liệu, API gateway, khởi tạo dự án Xcode VisionOS, khởi tạo dự án WebXR, pipeline CI/CD.

**Sprint 4 (20/4 - 1/5):** Máy chủ WebSocket + SDK client, quản lý cửa sổ không gian, thư viện component 3D, lớp đầu vào theo dõi tay, CRUD cho đội, kiểm thử tích hợp.

**Sprint 5 (4-15/5):** Lõi engine điều phối (Rust), máy trạng thái agent, trình kết xuất đồ thị nút (cả hai nền tảng), giao diện plugin v0, plugin nhà cung cấp OpenAI.

**Sprint 6 (18-29/5):** Lưu trữ + quản lý phiên bản quy trình, thực thi DAG, trực quan hóa thực thi thời gian thực, plugin nhà cung cấp Anthropic, tích hợp theo dõi mắt, âm thanh không gian.

### Phân bổ đội ngũ

5 đội hoạt động xuyên suốt các giai đoạn:

| Đội | Thành viên cốt lõi | Giai đoạn hoạt động |
|-------|-------------|---------------|
| Kiến trúc cốt lõi | Backend Architect, XR Interface Architect, Senior Dev, VisionOS Engineer | Từ Khám phá đến MVP |
| Trải nghiệm không gian | XR Immersive Dev, XR Cockpit Specialist, Metal Engineer, UX Architect, UI Designer | Từ Nền móng đến Beta |
| Điều phối | AI Engineer, Backend Architect, Senior Dev, API Tester | Từ MVP đến Beta |
| Phân phối nền tảng | Frontend Dev, Mobile App Builder, VisionOS Engineer, DevOps | Từ MVP đến Ra mắt |
| Ra mắt | Growth Hacker, Content Creator, App Store Optimizer, Visual Storyteller, Brand Guardian | Từ Beta đến Mở rộng |

### 5 rủi ro hàng đầu

| Rủi ro | Xác suất | Tác động | Giảm thiểu |
|------|------------|--------|------------|
| Apple từ chối ứng dụng VisionOS | Trung bình | Nguy cấp | Làm việc với Apple Developer Relations ở Tuần 4, xét duyệt trước vào Tuần 20 |
| Phân mảnh trình duyệt WebXR | Cao | Cao | Ma trận hỗ trợ trình duyệt ở Tuần 1, kiểm thử đa trình duyệt tự động |
| Xung đột đồng bộ nhiều người dùng | Trung bình | Cao | Đồng bộ dựa trên CRDT (Yjs) ngay từ đầu, làm nguyên mẫu ở giai đoạn Nền móng |
| Điều phối không mở rộng được | Trung bình | Nguy cấp | Mở rộng theo chiều ngang từ ngày đầu, kiểm thử tải gấp 10 lần trước Tuần 22 |
| Hiệu năng RealityKit với hơn 100 nút | Trung bình | Cao | Đo hiệu năng sớm, triển khai LOD culling, kết xuất instanced |

### Ngân sách: $121,500 -- $155,500 (không gồm nhân sự)

| Hạng mục | Chi phí ước tính |
|----------|---------------|
| Hạ tầng đám mây (35 tuần) | $35,000 - $45,000 |
| Phần cứng (3 Vision Pro, 2 Quest 3, Mac Studio) | $17,500 |
| Giấy phép và dịch vụ | $15,000 - $20,000 |
| Dịch vụ bên ngoài (pháp lý, bảo mật, PR) | $30,000 - $45,000 |
| Chi phí API AI (dev/test) | $8,000 |
| Dự phòng (15%) | $16,000 - $20,000 |

---

## 9. Kiến trúc giao diện không gian

**Agent:** XR Interface Architect

### The Command Theater

Không gian làm việc được bố trí như một nhà hát cong quanh người dùng:

```
                        OVERVIEW CANOPY
                     (pipeline topology)
                    ~~~~~~~~~~~~~~~~~~~~~~~~
                   /                        \
                  /     FOCUS ARC (120 deg)   \
                 /    primary node graph work   \
                /________________________________\
               |                                  |
    LEFT       |        USER POSITION             |       RIGHT
    UTILITY    |        (origin 0,0,0)            |       UTILITY
    RAIL       |                                  |       RAIL
               |__________________________________|
                \                                /
                 \      SHELF (below sightline) /
                  \   agent status, quick tools/
                   \_________________________ /
```

- **Focus Arc** (120 độ, 1.2-2.0m): Không gian làm việc chính với đồ thị nút
- **Overview Canopy** (phía trên, 2.5-4.0m): Cấu trúc pipeline thu nhỏ + bản đồ nhiệt sức khỏe
- **Utility Rails** (hai bên trái/phải): Thư viện agent, giám sát, log
- **Shelf** (dưới tầm mắt, 0.8-1.0m): Chạy/dừng, hoàn tác/làm lại, công cụ nhanh

### Hệ thống chiều sâu ba lớp

| Lớp | Độ sâu | Nội dung | Độ mờ đục |
|-------|-------|---------|---------|
| Tiền cảnh | 0.8 - 1.2m | Bảng đang hoạt động, bảng kiểm tra, modal | 100% |
| Trung cảnh | 1.2 - 2.5m | Đồ thị nút, kết nối, không gian làm việc | 100% |
| Hậu cảnh | 2.5 - 5.0m | Bản đồ tổng quan, trạng thái nền | 40-70% |

### Đồ thị nút trong 3D

**Dữ liệu chảy về phía người dùng.** Các nút xếp dọc theo trục z theo thứ tự thực thi:

```
NGƯỜI DÙNG (ở đây)
  z=0.0m   [Nút đầu ra]       -- Kết quả
  z=0.3m   [Nút biến đổi]     -- Bộ xử lý
  z=0.6m   [Nút agent]        -- Lời gọi LLM
  z=0.9m   [Nút truy xuất]    -- RAG, API
  z=1.2m   [Nút đầu vào]      -- Yếu tố kích hoạt
```

Các nhánh song song trải theo chiều ngang (trục x). Các nhánh điều kiện trải theo chiều dọc (trục y).

**Biểu diễn nút (3 mức LOD):**
- **LOD-0** (nghỉ, >1.5m): Hình chữ nhật kính mờ 12x8cm có biểu tượng loại, tên, ánh sáng trạng thái
- **LOD-1** (di qua, nhìn 400ms): Mở rộng thành 14x10cm, hiện các cổng, thông tin lần chạy gần nhất
- **LOD-2** (được chọn): Trượt ra tiền cảnh, mở rộng thành bảng chi tiết 30x40cm có chỉnh sửa cấu hình trực tiếp

**Kết nối dưới dạng ống phát sáng:**
- Đường kính 4mm khi nghỉ, 8mm khi truyền dữ liệu
- Mã hóa màu theo loại dữ liệu (trắng=văn bản, xanh lơ=có cấu trúc, hồng sẫm=hình ảnh, hổ phách=âm thanh, xanh lá=lời gọi công cụ)
- Hạt chuyển động thể hiện hướng và tốc độ luồng
- Tự gộp bó khi có hơn 3 kết nối song song giữa cùng hai lớp

### 7 trạng thái của agent

| Trạng thái | Ánh sáng viền | Bên trong | Âm thanh | Hạt |
|-------|-----------|----------|-------|-----------|
| Nghỉ | Xanh lá ổn định, thấp | Kính mờ tĩnh | Không | Không |
| Đang xếp hàng | Hổ phách nhấp nháy, 1Hz | Xoay nhẹ | Không | Trôi chậm ở đầu vào |
| Đang chạy | Xanh dương ổn định, vừa | Lấp lánh chuyển động | Tiếng rì không gian nhẹ | Chảy nhanh trên kết nối |
| Đang truyền | Xanh dương + luồng đầu ra | Lấp lánh + mảnh văn bản | Tiếng rì | Mảnh văn bản chảy về phía trước |
| Hoàn thành | Lóe trắng rồi xanh lá | Tĩnh | Chuông hoàn thành | Không |
| Lỗi | Đỏ nhấp nháy, 2Hz | Ánh đỏ | Âm cảnh báo (một lần) | Không |
| Tạm dừng | Hổ phách ổn định | Đứng hình + biểu tượng tạm dừng | Không | Đứng yên tại chỗ |

### Mô hình tương tác

| Hành động | VisionOS | Tay cầm WebXR | Giọng nói |
|--------|----------|-------------------|-------|
| Chọn nút | Nhìn + chụm ngón | Trỏ tia + cò | "Select [name]" |
| Di chuyển nút | Chụm + kéo | Nắm + di chuyển | -- |
| Nối cổng | Chụm cổng + kéo | Bóp cò tại cổng + kéo | "Connect [A] to [B]" |
| Dịch không gian làm việc | Kéo hai tay | Cần điều khiển | "Pan left/right" |
| Thu phóng | Dang/chụm hai tay | Đẩy/kéo cần điều khiển | "Zoom in/out" |
| Kiểm tra nút | Chụm + kéo về phía mình | Bóp cò hai lần | "Inspect [name]" |
| Chạy pipeline | Chạm nút trên Shelf | Nút cò | "Run pipeline" |
| Hoàn tác | Chạm hai lần bằng hai ngón | Nút B | "Undo" |

### Hiện diện khi cộng tác

Mỗi cộng tác viên được thể hiện bằng:
- **Đại diện đầu:** Khối cầu trong mờ có ảnh hồ sơ, xoay theo hướng đầu
- **Đại diện tay:** Mô hình tay mờ thể hiện trạng thái chụm/nắm
- **Hình nón ánh nhìn:** Hình nón 10 độ tinh tế cho biết họ đang nhìn đâu
- **Nhãn tên:** Luôn hướng về người xem, hiển thị hành động hiện tại ("đang sửa Nút X")

**Giải quyết xung đột:** Người sửa đầu tiên giữ khóa ghi; người thứ hai thấy "bị khóa bởi [tên]" kèm tùy chọn xin quyền hoặc nhân bản nút.

### Bố cục thích ứng

| Môi trường | Tỷ lệ nút | Số nút LOD-2 tối đa | Độ trải trục Z |
|-------------|-----------|-----------------|----------------|
| VisionOS cửa sổ | 4x3cm | 5 | 0.05m/lớp |
| VisionOS nhập vai | 12x8cm | 15 | 0.3m/lớp |
| WebXR desktop | 120x80px | 8 (lớp phủ) | Phép chiếu phối cảnh |
| WebXR nhập vai | 12x8cm | 12 | 0.3m/lớp |

### Kịch bản chuyển cảnh

Mọi chuyển cảnh đều phục vụ định hướng. Tối đa 600ms cho chuyển cảnh lớn, 200ms cho chuyển cảnh nhỏ, 0ms cho thao tác chọn.

| Chuyển cảnh | Thời lượng | Chuyển động chính |
|-----------|----------|------------|
| Tổng quan sang Tập trung | 600ms | Camera trôi đến mục tiêu, các vùng khác mờ còn 30% |
| Tập trung sang Chi tiết | 500ms | Nút trượt ra trước, mở rộng, kết nối sáng lên |
| Chi tiết về Tổng quan | 600ms | Bảng thu gọn, nút lùi lại, thấy toàn bộ cấu trúc |
| Chuyển vùng | 500ms | Vùng hiện tại trượt ra bên, vùng mới trượt vào |
| Cửa sổ sang Nhập vai | 1000ms | Viền tan biến, các nút mở rộng ra vị trí không gian đầy đủ |

### Biện pháp bảo đảm thoải mái

- Camera không tự di chuyển nếu người dùng không thao tác
- Đường chân trời ổn định (mặt phẳng ngang không bao giờ nghiêng)
- Tương tác chính trong khoảng 0.8-2.5m, +/-15 độ so với tầm mắt
- Nhắc nghỉ sau 45 phút (đổi ánh sáng nền, không dùng modal)
- Làm tối vùng ngoại vi khi di chuyển nhanh
- Mọi điều khiển thường dùng đều với tới được khi tay buông xuôi (chỉ dùng cổ tay/ngón tay)

---

## 10. Tổng hợp giữa các agent

### Các điểm cả 8 agent đồng thuận

1. **2D trước, không gian sau.** Mỗi agent đều độc lập đi đến kết luận này. Xây một dashboard web thật tốt trước, rồi dần thêm khả năng không gian.

2. **Gỡ lỗi là trường hợp sử dụng đột phá.** Product Researcher, UX Researcher và XR Interface Architect đều hội tụ ở điểm này: lớp phủ không gian của vết thực thi lên cấu trúc quy trình là nơi 3D thật sự vượt trội 2D.

3. **WebXR thay vì VisionOS để tiếp cận ban đầu.** Khoảng 1 triệu máy Vision Pro không đủ nuôi một doanh nghiệp. WebXR trên trình duyệt là chìa khóa phân phối.

4. **Kịch bản cộng tác "phòng tác chiến".** Nhiều agent nhấn mạnh ứng phó sự cố theo nhóm là giá trị không gian mạnh nhất: các đội cùng vào một không gian 3D chung để gỡ lỗi pipeline đang hỏng.

5. **Hiển thị dần là điều thiết yếu.** Nghiên cứu UX, giao diện không gian và Hỗ trợ đều nhấn mạnh rằng độ phức tạp không gian phải lộ dần, không bao giờ dồn hết lên người dùng lần đầu.

6. **Giọng nói là bộ tăng tốc cho người dùng thành thạo.** Cả UX Researcher và XR Interface Architect đều coi lệnh thoại là "dòng lệnh của điện toán không gian", thiết yếu cho khả năng tiếp cận và hiệu suất của chuyên gia.

### Các bất đồng chính cần giải quyết

| Bất đồng | Quan điểm A | Quan điểm B | Hướng giải quyết |
|---------|-----------|-----------|-------------------|
| **Giá** | Growth Hacker: $29-59/user/mo | Trend Researcher: $99-249/user/mo | Thử nghiệm A/B trong bản beta |
| **Ưu tiên VisionOS** | Kiến trúc: Giai đoạn 3 (Tuần 13+) | Giao diện không gian: Đặc tả đầy đủ đã sẵn sàng | Xây WebXR trước, VisionOS khi đã được kiểm chứng |
| **Ngôn ngữ điều phối** | Kiến trúc: Rust | Kế hoạch dự án: Không nêu | Rust phù hợp cho thực thi DAG đòi hỏi hiệu năng cao |
| **Phạm vi MVP** | Kiến trúc: Chỉ 2D ở Giai đoạn 1 | Thương hiệu: Dẫn đầu bằng không gian | 2D trước, nhưng bảo đảm mọi demo đều có không gian |
| **Nền tảng cộng đồng** | Hỗ trợ: Ưu tiên Discord | Marketing: Discord + mã nguồn mở | Cả hai: Discord cho cộng đồng, GitHub cho tương tác với lập trình viên |

### Bài tập này minh họa điều gì

Tài liệu khám phá này do 8 agent chuyên biệt chạy song song tạo ra, mỗi agent mang chuyên môn sâu đến một mục tiêu chung. Các agent độc lập đi đến những kết luận nhất quán, đồng thời đưa ra insight chuyên ngành mà một người đa năng khó tự tạo ra:

- **Product Trend Researcher** tìm ra dữ liệu doanh số Vision Pro đáng suy ngẫm, làm thay đổi toàn bộ chiến lược
- **Backend Architect** thiết kế engine điều phối bằng Rust mà không đội nào thiên về marketing nghĩ đến
- **Brand Guardian** tạo ra một ngành hàng ("SpatialAIOps") thay vì cạnh tranh trong ngành hàng có sẵn
- **UX Researcher** nhận ra điện toán không gian gây cản trở cho tác vụ tham số, một phát hiện trái trực giác
- **XR Interface Architect** thiết kế cấu trúc "dữ liệu chảy về phía bạn", khớp với nhận thức không gian tự nhiên
- **Project Shepherd** xác định ba vai trò nút thắt có thể làm lệch toàn bộ tiến độ
- **Growth Hacker** thiết kế vòng lặp lan truyền dựa riêng vào tính dễ chia sẻ của điện toán không gian
- **Support Responder** biến chính khả năng AI của sản phẩm thành điểm khác biệt về hỗ trợ

Kết quả là một kế hoạch sản phẩm toàn diện, liên chức năng, có thể làm cơ sở cho việc phát triển thực tế, được tạo ra trong một phiên duy nhất bởi một agency gồm các agent AI phối hợp với nhau.
