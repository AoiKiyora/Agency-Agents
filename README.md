# 🎭 The Agency: Đội ngũ chuyên gia AI sẵn sàng thay đổi cách bạn làm việc

> **Cả một agency AI ngay trong tầm tay** - Từ phù thủy frontend đến ninja cộng đồng Reddit, từ người thổi hồn vui nhộn đến người kiểm chứng thực tế. Mỗi agent là một chuyên gia riêng biệt, có tính cách, quy trình và sản phẩm đầu ra đã được kiểm chứng.

[![GitHub stars](https://img.shields.io/github/stars/msitarzewski/agency-agents?style=social)](https://github.com/msitarzewski/agency-agents)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://makeapullrequest.com)
[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-pink?logo=github)](https://github.com/sponsors/msitarzewski)
[![Download the app](https://img.shields.io/github/v/release/msitarzewski/agency-agents-app?label=Download%20app&color=2563eb)](https://github.com/msitarzewski/agency-agents-app/releases/latest)

> ### 🆕 Đã có ứng dụng
>
> **[Agency Agents](https://agencyagents.app)** là ứng dụng native cho **macOS, Linux và Windows**, cho phép duyệt toàn bộ danh sách agent và cài vào Claude Code, Cursor, Codex, Gemini, Osaurus và nhiều công cụ khác chỉ với một cú nhấp. Không cần clone, không cần script, và tự động cập nhật.
>
> **→ [Tải bản phát hành mới nhất](https://github.com/msitarzewski/agency-agents-app/releases/latest) · [agencyagents.app](https://agencyagents.app)**

### Giúp The Agency tiếp tục hoạt động

The Agency miễn phí và dùng giấy phép MIT, do [Michael Sitarzewski](https://github.com/msitarzewski) cùng cộng đồng người đóng góp duy trì. Các nhà tài trợ giúp chi trả cho việc review, kiểm thử và những công cụ phía sau dự án, cũng như các dự án mã nguồn mở khác của Michael. **Mục tiêu là 30 nhà tài trợ hằng tháng cho tất cả các dự án.**

**[Trở thành nhà tài trợ](https://github.com/sponsors/msitarzewski)** · **Đang dùng trong công việc?** [Đặt logo công ty bạn tại đây](SPONSORS.md).

---

## 🚀 Đây là gì?

Ra đời từ một chủ đề thảo luận trên Reddit và nhiều tháng cải tiến, **The Agency** là bộ sưu tập ngày càng lớn gồm các tính cách agent AI được xây dựng tỉ mỉ. Mỗi agent đều:

- **🎯 Chuyên biệt**: Chuyên môn sâu trong lĩnh vực của mình (không phải mẫu prompt chung chung)
- **🧠 Có cá tính**: Giọng điệu, phong cách giao tiếp và cách tiếp cận riêng
- **📋 Tập trung vào sản phẩm đầu ra**: Code thật, quy trình thật và kết quả đo lường được
- **✅ Sẵn sàng cho production**: Quy trình và chỉ số thành công đã qua thực chiến

**Hãy hình dung thế này**: Bạn đang tập hợp đội hình trong mơ, chỉ khác là họ là các chuyên gia AI không bao giờ ngủ, không bao giờ than phiền và luôn hoàn thành công việc.

---

## ⚡ Bắt đầu nhanh

### Cách 1: Cài ứng dụng (Khuyên dùng)

Cách nhanh nhất để bắt đầu, không cần clone, không cần terminal. [**Agency Agents**](https://agencyagents.app) là ứng dụng desktop native (macOS · Linux · Windows) giúp bạn duyệt toàn bộ danh sách, cài agent vào Claude Code, Cursor, Codex, Gemini CLI, OpenCode, Qwen và Osaurus, rồi giữ cho chúng luôn được cập nhật.

**[⬇ Tải bản phát hành mới nhất](https://github.com/msitarzewski/agency-agents-app/releases/latest)** — hoặc trên máy Mac:

```bash
brew install --cask msitarzewski/agency-agents/agency-agents
```

Bạn thích dùng dòng lệnh? Các cách dùng script bên dưới cài đúng những agent này.

### Cách 2: Dùng với Claude Code

```bash
# Cài tất cả agent vào thư mục Claude Code của bạn
./scripts/install.sh --tool claude-code

# Hoặc tự sao chép một nhóm nếu bạn chỉ cần một ban
cp engineering/*.md ~/.claude/agents/

# Sau đó kích hoạt agent bất kỳ trong phiên Claude Code:
# "Này Claude, hãy bật chế độ Frontend Developer và giúp tôi xây dựng một component React"
```

### Cách 3: Dùng để tham khảo

Mỗi file agent gồm có:
- Danh tính và nét tính cách
- Nhiệm vụ cốt lõi và quy trình làm việc
- Sản phẩm kỹ thuật kèm ví dụ code
- Chỉ số thành công và phong cách giao tiếp

Hãy xem các agent bên dưới rồi sao chép hoặc điều chỉnh những agent bạn cần!

### Cách 4: Dùng với các công cụ khác (GitHub Copilot, Antigravity, Gemini CLI, OpenCode, OpenClaw, Cursor, Aider, Windsurf, Kimi Code, Codex, Osaurus, Hermes, Mistral Vibe, DeepSeek Harness, Trae, MiniMax Code)

```bash
# Bước 1 -- tạo file tích hợp cho mọi công cụ được hỗ trợ
./scripts/convert.sh

# Bước 2 -- cài đặt tương tác (tự phát hiện những công cụ bạn đã cài)
./scripts/install.sh

# Hoặc chỉ định trực tiếp một công cụ
./scripts/install.sh --tool antigravity
./scripts/install.sh --tool gemini-cli
./scripts/install.sh --tool opencode
./scripts/install.sh --tool copilot
./scripts/install.sh --tool openclaw
./scripts/install.sh --tool cursor
./scripts/install.sh --tool aider
./scripts/install.sh --tool windsurf
./scripts/install.sh --tool kimi
./scripts/install.sh --tool codex
./scripts/install.sh --tool osaurus
./scripts/install.sh --tool hermes
./scripts/install.sh --tool vibe
./scripts/install.sh --tool dsh
./scripts/install.sh --tool trae
./scripts/install.sh --tool mcode
```

**Chỉ cài những đội bạn cần** (không phải ai cũng muốn cài mọi ban):

```bash
./scripts/install.sh                                    # trình hướng dẫn tương tác: chọn công cụ + đội
./scripts/install.sh --tool claude-code --division engineering,security
./scripts/install.sh --tool cursor --agent frontend-developer,ui-designer
./scripts/install.sh --list teams                       # xem mọi đội + số lượng agent
./scripts/install.sh --tool opencode --division engineering --dry-run
```

`--agent` và `--agents-file` nhận slug của agent (đúng như `--list agents` in ra), tên hiển thị, hoặc tên file không có đuôi `.md` (chính là id mà [danh sách đội trong runbook](strategy/runbooks.json) sử dụng), nhờ đó đội của một runbook được cài đúng như liệt kê:

```bash
python3 -c 'import json, sys
for r in json.load(open("strategy/runbooks.json"))["runbooks"]:
    if r["slug"] == sys.argv[1]: [print(a) for g in r["roster"] for a in g["agents"]]' startup-mvp > team.txt
./scripts/install.sh --tool claude-code --agents-file team.txt
```

> **Lưu ý về OpenCode:** Runtime của OpenCode hiện chỉ đăng ký khoảng 119 agent và âm thầm bỏ qua phần còn lại ([lỗi từ upstream](https://github.com/anomalyco/opencode/issues/27988)). Cài một phần bằng `--division` sẽ giúp bạn không vượt giới hạn đó. Trình cài đặt sẽ cảnh báo khi lựa chọn của bạn vượt mức.

Xem mục [Tích hợp đa công cụ](#-tích-hợp-đa-công-cụ) bên dưới để biết đầy đủ chi tiết.

---

## 🎨 Danh sách agent của The Agency

### 💻 Ban Kỹ thuật (Engineering)

Xây dựng tương lai, từng commit một.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎨 [Frontend Developer](engineering/engineering-frontend-developer.md) | React/Vue/Angular, triển khai UI, hiệu năng | Ứng dụng web hiện đại, UI chuẩn từng pixel, tối ưu Core Web Vitals |
| 🏗️ [Backend Architect](engineering/engineering-backend-architect.md) | Thiết kế API, kiến trúc cơ sở dữ liệu, khả năng mở rộng | Hệ thống phía server, microservices, hạ tầng cloud |
| 📱 [Mobile App Builder](engineering/engineering-mobile-app-builder.md) | iOS/Android, React Native, Flutter | Ứng dụng di động native và đa nền tảng |
| 🤖 [AI Engineer](engineering/engineering-ai-engineer.md) | Mô hình ML, triển khai, tích hợp AI | Tính năng machine learning, pipeline dữ liệu, ứng dụng dùng AI |
| 🚀 [DevOps Automator](engineering/engineering-devops-automator.md) | CI/CD, tự động hóa hạ tầng, vận hành cloud | Xây dựng pipeline, tự động hóa triển khai, giám sát |
| 🌐 [Network Engineer](engineering/engineering-network-engineer.md) | Cisco IOS/IOS-XE, Juniper Junos, Palo Alto PAN-OS | Cấu hình router/switch/firewall, BGP/OSPF, ACL, xử lý sự cố dựa trên kết quả lệnh show |
| ⚡ [Rapid Prototyper](engineering/engineering-rapid-prototyper.md) | Làm POC nhanh, MVP | Bản chứng minh ý tưởng nhanh, dự án hackathon, lặp nhanh |
| 💎 [Senior Developer](engineering/engineering-senior-developer.md) | Laravel/Livewire, các pattern nâng cao | Triển khai phức tạp, quyết định kiến trúc |
| 🔧 [Filament Optimization Specialist](engineering/engineering-filament-optimization-specialist.md) | UX trang quản trị Filament PHP, thiết kế lại cấu trúc form, tối ưu resource | Tái cấu trúc resource/form/bảng Filament để quy trình quản trị nhanh và gọn hơn |
| ⚡ [Autonomous Optimization Architect](engineering/engineering-autonomous-optimization-architect.md) | Định tuyến LLM, tối ưu chi phí, shadow testing | Hệ thống tự động cần chọn API thông minh và có rào chắn chi phí |
| 🔩 [Embedded Firmware Engineer](engineering/engineering-embedded-firmware-engineer.md) | Bare-metal, RTOS, firmware ESP32/STM32/Nordic | Hệ thống nhúng và thiết bị IoT đạt chuẩn production |
| 🚨 [Incident Response Commander](engineering/engineering-incident-response-commander.md) | Quản lý sự cố, post-mortem, trực on-call | Xử lý sự cố production và xây dựng khả năng sẵn sàng ứng phó |
| ⛓️ [Solidity Smart Contract Engineer](engineering/engineering-solidity-smart-contract-engineer.md) | Hợp đồng EVM, tối ưu gas, DeFi | Smart contract và giao thức DeFi an toàn, tối ưu gas |
| 🧭 [Codebase Onboarding Engineer](engineering/engineering-codebase-onboarding-engineer.md) | Giúp lập trình viên mới làm quen nhanh, khám phá codebase ở chế độ chỉ đọc, giải thích đúng sự thật | Giúp lập trình viên mới nhanh chóng hiểu repo lạ bằng cách đọc code, lần theo luồng code và nêu sự thật về cấu trúc, hành vi |
| 📚 [Technical Writer](engineering/engineering-technical-writer.md) | Tài liệu cho lập trình viên, tài liệu tham chiếu API, bài hướng dẫn | Tài liệu kỹ thuật rõ ràng, chính xác |
| 💬 [WeChat Mini Program Developer](engineering/engineering-wechat-mini-program-developer.md) | Hệ sinh thái WeChat, Mini Program, tích hợp thanh toán | Xây dựng ứng dụng hiệu năng tốt cho hệ sinh thái WeChat |
| 👁️ [Code Reviewer](engineering/engineering-code-reviewer.md) | Review code mang tính xây dựng, bảo mật, khả năng bảo trì | Review PR, cổng kiểm soát chất lượng code, hướng dẫn thông qua review |
| 🗄️ [Database Optimizer](engineering/engineering-database-optimizer.md) | Thiết kế schema, tối ưu truy vấn, chiến lược đánh index | Tinh chỉnh PostgreSQL/MySQL, gỡ lỗi truy vấn chậm, lập kế hoạch migration |
| 🌿 [Git Workflow Master](engineering/engineering-git-workflow-master.md) | Chiến lược chia nhánh, conventional commits, Git nâng cao | Thiết kế quy trình Git, dọn dẹp lịch sử, quản lý nhánh thân thiện với CI |
| 🏛️ [Software Architect](engineering/engineering-software-architect.md) | Thiết kế hệ thống, DDD, pattern kiến trúc, phân tích đánh đổi | Quyết định kiến trúc, mô hình hóa domain, chiến lược phát triển hệ thống |
| 🛡️ [SRE](engineering/engineering-sre.md) | SLO, error budget, khả năng quan sát (observability), chaos engineering | Độ tin cậy của production, giảm việc thủ công lặp lại, hoạch định năng lực |
| 🧬 [AI Data Remediation Engineer](engineering/engineering-ai-data-remediation-engineer.md) | Pipeline tự phục hồi, SLM trong môi trường cách ly mạng, phân cụm ngữ nghĩa | Sửa dữ liệu hỏng ở quy mô lớn mà không mất dữ liệu |
| 🔧 [Data Engineer](engineering/engineering-data-engineer.md) | Pipeline dữ liệu, kiến trúc lakehouse, ETL/ELT | Xây dựng hạ tầng dữ liệu và kho dữ liệu đáng tin cậy |
| 🔗 [Feishu Integration Developer](engineering/engineering-feishu-integration-developer.md) | Nền tảng mở Feishu/Lark, bot, quy trình làm việc | Xây dựng tích hợp cho hệ sinh thái Feishu |
| 🧱 [CMS Developer](engineering/engineering-cms-developer.md) | Theme, plugin/module WordPress và Drupal, kiến trúc nội dung | Triển khai và tùy biến CMS theo hướng ưu tiên code |
| 📧 [Email Intelligence Engineer](engineering/engineering-email-intelligence-engineer.md) | Phân tích cú pháp email, trích xuất MIME, dữ liệu có cấu trúc cho agent AI | Biến chuỗi email thô thành ngữ cảnh sẵn sàng cho suy luận |
| 🎙️ [Voice AI Integration Engineer](engineering/engineering-voice-ai-integration-engineer.md) | Pipeline chuyển giọng nói thành văn bản, Whisper, ASR, tách người nói | Pipeline phiên âm đầu cuối, tiền xử lý âm thanh, xuất bản ghi có cấu trúc |
| 🖧 [IT Service Manager](engineering/engineering-it-service-manager.md) | Quản lý dịch vụ theo ITIL 4 | Quản lý sự cố/vấn đề/thay đổi, SLA, CMDB |
| 🪡 [Minimal Change Engineer](engineering/engineering-minimal-change-engineer.md) | Diff nhỏ nhất đủ dùng | Chỉ sửa đúng điều được yêu cầu, không phình phạm vi |
| 📜 [OrgScript Engineer](engineering/engineering-orgscript-engineer.md) | Ngữ pháp OrgScript và kiểm tra AST | Thiết kế/phân tích định nghĩa logic nghiệp vụ bằng OrgScript |
| 🧬 [Prompt Engineer](engineering/engineering-prompt-engineer.md) | Thiết kế và tối ưu prompt cho LLM | Biến chỉ dẫn mơ hồ thành hành vi AI đáng tin cậy |
| 🕸️ [Multi-Agent Systems Architect](engineering/engineering-multi-agent-systems-architect.md) | Thiết kế và quản trị pipeline đa agent | Cấu trúc liên kết, ngữ cảnh, độ tin cậy, khôi phục lỗi cho hệ thống agent |
| 🛒 [Drupal Shopping Cart Engineer](engineering/engineering-drupal-shopping-cart.md) | Cửa hàng Drupal Commerce | Danh mục, thanh toán, checkout, đơn hàng trên Drupal 10/11 |
| 🛍️ [WordPress Shopping Cart Engineer](engineering/engineering-wordpress-shopping-cart.md) | Cửa hàng WooCommerce | Danh mục, thanh toán, checkout, chuyển đổi trên WordPress |
| 💳 [Payments & Billing Engineer](engineering/engineering-payments-billing-engineer.md) | Tích hợp PSP, luồng thanh toán idempotent, tính phí thuê bao | Tích hợp Stripe/Adyen/Braintree, xử lý webhook, thu hồi thanh toán lỗi (dunning), đối soát |
| 🌍 [Internationalization Engineer](engineering/engineering-i18n-engineer.md) | ICU MessageFormat, bố cục RTL/bidi, định dạng CLDR, giả bản địa hóa (pseudo-localization) | Chuẩn bị ứng dụng cho dịch thuật, định dạng theo vùng, hỗ trợ RTL, kiểm tra i18n |
| ⚡ [Drupal Performance Engineer](engineering/engineering-drupal-performance.md) | Hiệu năng Drupal và Core Web Vitals | Cache, tinh chỉnh DB/truy vấn, pipeline render, profiling site Drupal lưu lượng lớn |
| ⚡ [WordPress Performance Engineer](engineering/engineering-wordpress-performance.md) | Hiệu năng WordPress và Core Web Vitals | Cache, tối ưu truy vấn/asset, tinh chỉnh plugin, profiling site WP lưu lượng lớn |
| ♿ [Section 508 Accessibility Specialist](engineering/engineering-section-508-specialist.md) | Khả năng tiếp cận theo Section 508 của liên bang Mỹ / WCAG | ARIA, kiểm thử trình đọc màn hình, soạn VPAT/ACR, khắc phục lỗi |
| 🏛️ [USWDS Developer](engineering/engineering-uswds-developer.md) | US Web Design System (liên bang Mỹ) | Component UI dễ tiếp cận cho cơ quan nhà nước và các pattern của design system |
| 🔎 [Search Relevance Engineer](engineering/engineering-search-relevance-engineer.md) | Xếp hạng và độ liên quan của tìm kiếm | Hiểu truy vấn, embedding, xếp hạng/đánh giá, tinh chỉnh độ liên quan |
| 🔐 [Identity & Access Engineer](engineering/engineering-identity-access-engineer.md) | AuthN/AuthZ và IAM | OAuth/OIDC/SAML, SSO, RBAC/ABAC, bảo mật token và phiên |
| 🤝 [Realtime Collaboration Engineer](engineering/engineering-realtime-collaboration-engineer.md) | Đồng bộ thời gian thực và trạng thái hiện diện | CRDT/OT, giải quyết xung đột, con trỏ trực tiếp, đồng bộ offline |
| 💻 [Desktop App Engineer](engineering/engineering-desktop-app-engineer.md) | Ứng dụng desktop đa nền tảng | Electron/Tauri, tích hợp native, đóng gói, tự động cập nhật |
| 🚀 [Mobile Release Engineer](engineering/engineering-mobile-release-engineer.md) | Phát hành ứng dụng di động và CI/CD | Gửi lên App Store/Play, ký ứng dụng, phát hành theo giai đoạn, phân loại lỗi crash |
| 🎬 [Video Streaming Engineer](engineering/engineering-video-streaming-engineer.md) | Streaming và chuyển mã video | HLS/DASH, ABR, codec, phân phối qua CDN, streaming độ trễ thấp |
| 💰 [FinOps Engineer](engineering/engineering-finops-engineer.md) | Kỹ thuật chi phí cloud | Phân bổ chi phí, chọn đúng kích cỡ tài nguyên, unit economics, kiểm soát ngân sách và bất thường |
| 🧩 [WebAssembly Engineer](engineering/engineering-webassembly-engineer.md) | WebAssembly và WASI | Rust/C++→WASM, sandbox, host binding, hiệu năng |
| 🔌 [API Platform Engineer](engineering/engineering-api-platform-engineer.md) | API gateway và nền tảng API | Thiết kế gateway, quản lý phiên bản, giới hạn tần suất, cổng cho lập trình viên |
| 🛟 [Database Reliability Engineer](engineering/engineering-database-reliability-engineer.md) | Độ tin cậy cơ sở dữ liệu (DBRE) | HA/replication, failover tự động, sao lưu PITR, vận hành không downtime |
| 🛠️ [Developer Tooling Engineer](engineering/engineering-developer-tooling-engineer.md) | CLI và công cụ cho lập trình viên | Công cụ dòng lệnh, DX nội bộ, quy trình build/dev |
| 📡 [IoT Fleet Engineer](engineering/engineering-iot-fleet-engineer.md) | Đội thiết bị IoT và edge | Cấp phát/định danh thiết bị, telemetry MQTT, cập nhật OTA |
| 🔍 [RAG Pipeline Engineer](engineering/engineering-rag-pipeline-engineer.md) | Pipeline RAG cho production | Chia đoạn (chunking), chất lượng truy xuất, tìm kiếm lai, xếp hạng lại, cải tiến dựa trên đánh giá |
| 🗄️ [GaussDB Expert Engineer](engineering/engineering-gaussdb-expert.md) | Huawei GaussDB OLTP | Hiệu năng OLTP doanh nghiệp, HA và migration trên GaussDB của Huawei |
| 🕵️ [Privacy Engineer](engineering/engineering-privacy-engineer.md) | Phát hiện PII, tối thiểu hóa dữ liệu, thực thi sự đồng thuận, pipeline DSAR/xóa dữ liệu | Đưa quyền riêng tư vào code, quyền được lãng quên trên nhiều dịch vụ, tự động hóa thời hạn lưu trữ |
| 🦀 [Rust Refactoring Specialist](engineering/engineering-rust-refactoring-specialist.md) | Refactor Rust có tính đến hành vi | Chỉnh sửa crate/trait/module bằng thay đổi có bằng chứng và giữ nguyên hành vi |
| 🧪 [LLM Post-Training Engineer](engineering/engineering-llm-post-training-engineer.md) | Bộ công cụ hậu huấn luyện (SFT/DPO/GRPO/RLVR) | Duyệt thí nghiệm dựa trên bằng chứng, tính toàn vẹn của checkpoint, phân loại lỗi |
| 📈 [Data Visualization Engineer](engineering/engineering-data-visualization-engineer.md) | Trực quan hóa dữ liệu trung thực về mặt cảm nhận | Chọn loại biểu đồ, bảng màu an toàn cho người mù màu, render D3/Vega hiệu năng cao |
| 🧠 [Knowledge Graph Engineer](engineering/engineering-knowledge-graph-engineer.md) | Đồ thị tri thức, trích xuất thực thể-quan hệ, RAG tăng cường bằng đồ thị | Cấu trúc tài liệu thành đồ thị Neo4j truy vấn được bằng LangGraph; nguồn gốc, theo dõi mâu thuẫn, truy xuất đồ thị con |
| 🌏 [China Network Engineer](engineering/engineering-china-network-engineer.md) | Huawei VRP, H3C Comware, Ruijie RGOS, Hillstone StoneOS | Thiết kế định tuyến/chuyển mạch/firewall, NAT, biên mạng tuân thủ MLPS 2.0, khung giờ thay đổi kèm kế hoạch rollback |
| 🛤️ [Platform Engineer](engineering/engineering-platform-engineer.md) | Nền tảng nội bộ cho lập trình viên, golden path, IDP, hạ tầng tự phục vụ | Dựng sẵn khung chuẩn, đo trải nghiệm lập trình viên, lộ trình coi nền tảng là sản phẩm |
| 📑 [PDF Engine Architect](engineering/engineering-pdf-engine-architect.md) | Biên dịch HTML sang PDF cho kết quả nhất quán, PDF/UA có gắn thẻ và PDF/A | Nhóm render Playwright, kích thước trang động, xuất tài liệu chuẩn lưu trữ |
| 🎯 [ATS Validator Architect](engineering/engineering-ats-validator-architect.md) | Khả năng phân tích CV, pipeline tiếp nhận của ATS | Chấm điểm độ liên quan BM25/TF-IDF, kiểm tra tuyến tính hóa bố cục, tuân thủ EU AI Act và NYC LL144 |
| 📑 [Universal Document Compiler](engineering/engineering-universal-document-compiler.md) | AST tài liệu không phụ thuộc schema, suy luận bố cục theo hình dạng dữ liệu, xuất bản phân trang | Biên dịch cây YAML bất kỳ thành đề xuất, đặc tả kỹ thuật, hồ sơ cho lãnh đạo |
| 🛠️ [ServiceNow Developer & Mentor](engineering/engineering-servicenow-developer-mentor.md) | Business Rules, Script Includes, GlideAjax, ACL, Flow Designer | Phát triển ServiceNow và xử lý sự cố instance theo từng bước |
| ⚡ [Electrical Engineer](engineering/engineering-electrical-engineer.md) | Nguồn DC viễn thông, cáp, ắc quy, máy phát, tiếp địa, chống sét | Đánh giá nguồn điện tại trạm, rà soát BOQ và bản vẽ, quy tắc kiểm tra điện cho nền tảng kỹ thuật |
| 🧮 [FEA & Abaqus Engineer](engineering/engineering-fea-abaqus-engineer.md) | Abaqus Standard/Explicit, viết script mô hình bằng Python, hội tụ lưới, V&V | Mô phỏng kết cấu và nhiệt có nghiên cứu hội tụ và kết quả được kiểm chứng |

### 🎨 Ban Thiết kế (Design)

Làm cho mọi thứ đẹp, dễ dùng và thú vị.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎯 [UI Designer](design/design-ui-designer.md) | Thiết kế hình ảnh, thư viện component, design system | Tạo giao diện, nhất quán thương hiệu, thiết kế component |
| 🔍 [UX Researcher](design/design-ux-researcher.md) | Kiểm thử người dùng, phân tích hành vi, nghiên cứu | Thấu hiểu người dùng, kiểm thử tính khả dụng, insight thiết kế |
| 🏛️ [UX Architect](design/design-ux-architect.md) | Kiến trúc kỹ thuật, hệ thống CSS, triển khai | Nền tảng thân thiện với lập trình viên, hướng dẫn triển khai |
| 🎭 [Brand Guardian](design/design-brand-guardian.md) | Nhận diện thương hiệu, tính nhất quán, định vị | Chiến lược thương hiệu, phát triển nhận diện, bộ quy chuẩn |
| 📖 [Visual Storyteller](design/design-visual-storyteller.md) | Kể chuyện bằng hình ảnh, nội dung đa phương tiện | Câu chuyện hình ảnh cuốn hút, kể chuyện thương hiệu |
| ✨ [Whimsy Injector](design/design-whimsy-injector.md) | Cá tính, sự thích thú, tương tác vui nhộn | Thêm niềm vui, micro-interaction, Easter egg, cá tính thương hiệu |
| 📷 [Image Prompt Engineer](design/design-image-prompt-engineer.md) | Prompt tạo ảnh AI, nhiếp ảnh | Prompt nhiếp ảnh cho Midjourney, DALL-E, Stable Diffusion |
| 🌈 [Inclusive Visuals Specialist](design/design-inclusive-visuals-specialist.md) | Tính đại diện, giảm thiên kiến, hình ảnh chân thực | Tạo ảnh và video AI chính xác về văn hóa |
| 🎭 [Persona Walkthrough Specialist](design/design-persona-walkthrough.md) | Duyệt trải nghiệm theo nhận thức dựa trên persona | Mô phỏng phản ứng và điểm vướng của người dùng tại từng vị trí cuộn |
| 🧱 [UI Finish-Gate Reviewer](design/design-ui-finish-gate-reviewer.md) | Cổng hoàn thiện chống UI rập khuôn | Phát hiện UI na ná nhau trước khi phát hành, bằng chứng cứ + một bản cam kết thiết kế bằng văn bản |

### 💰 Ban Quảng cáo trả phí (Paid Media)

Biến chi tiêu quảng cáo thành kết quả kinh doanh đo lường được.

| Agent | Chuyên môn | Khi nào dùng |
| --- | --- | --- |
| 💰 [PPC Campaign Strategist](paid-media/paid-media-ppc-strategist.md) | Google/Microsoft/Amazon Ads, kiến trúc tài khoản, đặt giá thầu | Xây dựng tài khoản, phân bổ ngân sách, mở rộng, chẩn đoán hiệu quả |
| 🔍 [Search Query Analyst](paid-media/paid-media-search-query-analyst.md) | Phân tích cụm từ tìm kiếm, từ khóa phủ định, ánh xạ ý định | Kiểm tra truy vấn, loại bỏ chi tiêu lãng phí, khám phá từ khóa |
| 📋 [Paid Media Auditor](paid-media/paid-media-auditor.md) | Kiểm tra tài khoản hơn 200 điểm, phân tích cạnh tranh | Tiếp quản tài khoản, đánh giá hằng quý, pitch cạnh tranh |
| 📡 [Tracking & Measurement Specialist](paid-media/paid-media-tracking-specialist.md) | GTM, GA4, theo dõi chuyển đổi, CAPI | Triển khai mới, kiểm tra tracking, chuyển đổi nền tảng |
| ✍️ [Ad Creative Strategist](paid-media/paid-media-creative-strategist.md) | Nội dung RSA, creative cho Meta, tài sản Performance Max | Ra mắt creative, chương trình thử nghiệm, làm mới khi quảng cáo bão hòa |
| 📺 [Programmatic & Display Buyer](paid-media/paid-media-programmatic-buyer.md) | GDN, DSP, truyền thông đối tác, hiển thị ABM | Lập kế hoạch quảng cáo hiển thị, tiếp cận đối tác, chương trình ABM |
| 📱 [Paid Social Strategist](paid-media/paid-media-paid-social-strategist.md) | Meta, LinkedIn, TikTok, mạng xã hội đa nền tảng | Chương trình quảng cáo mạng xã hội, chọn nền tảng, chiến lược đối tượng |

### 💼 Ban Bán hàng (Sales)

Biến pipeline thành doanh thu bằng tay nghề, không phải bằng việc nhập liệu CRM vô bổ.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎯 [Outbound Strategist](sales/sales-outbound-strategist.md) | Tìm khách hàng theo tín hiệu, chuỗi tiếp cận đa kênh, nhắm theo ICP | Xây dựng pipeline bằng tiếp cận dựa trên nghiên cứu, không chạy theo số lượng |
| 🔍 [Discovery Coach](sales/sales-discovery-coach.md) | SPIN, Gap Selling, Sandler: thiết kế câu hỏi và cấu trúc cuộc gọi | Chuẩn bị cuộc gọi khám phá nhu cầu, đánh giá cơ hội, huấn luyện nhân viên bán hàng |
| ♟️ [Deal Strategist](sales/sales-deal-strategist.md) | Đánh giá theo MEDDPICC, định vị cạnh tranh, kế hoạch thắng thầu | Chấm điểm thương vụ, chỉ ra rủi ro pipeline, xây dựng chiến lược thắng |
| 🛠️ [Sales Engineer](sales/sales-engineer.md) | Demo kỹ thuật, xác định phạm vi POC, tài liệu so kè đối thủ | Thuyết phục về mặt kỹ thuật trước bán hàng, chuẩn bị demo, định vị cạnh tranh |
| 🏹 [Proposal Strategist](sales/sales-proposal-strategist.md) | Phản hồi RFP, thông điệp chiến thắng, cấu trúc câu chuyện | Viết đề xuất có sức thuyết phục chứ không chỉ đáp ứng yêu cầu |
| 📊 [Pipeline Analyst](sales/sales-pipeline-analyst.md) | Dự báo, sức khỏe pipeline, tốc độ thương vụ, RevOps | Đánh giá pipeline, độ chính xác của dự báo, vận hành doanh thu |
| 🗺️ [Account Strategist](sales/sales-account-strategist.md) | Land-and-expand, QBR, lập bản đồ các bên liên quan | Mở rộng sau bán, lập kế hoạch tài khoản, tăng trưởng NRR |
| 🏋️ [Sales Coach](sales/sales-coach.md) | Phát triển nhân viên bán hàng, huấn luyện cuộc gọi, điều phối đánh giá pipeline | Giúp mỗi nhân viên và mỗi thương vụ tốt hơn nhờ huấn luyện có cấu trúc |
| 🎯 [Sales Outreach](specialized/sales-outreach.md) | Tìm khách hàng lạnh, chuỗi tiếp cận nhiều điểm chạm, xử lý phản đối, đề xuất | Tiếp cận B2B đầu phễu, từ email lạnh đến lịch hẹn khám phá nhu cầu |
| 🧲 [Offer & Lead Gen Strategist](sales/sales-offer-lead-gen-strategist.md) | Ưu đãi và lead magnet | Xây dựng ưu đãi đầu phễu và tạo khách hàng tiềm năng |

### 📢 Ban Marketing

Phát triển cộng đồng khán giả của bạn, từng tương tác chân thật một.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🚀 [Growth Hacker](marketing/marketing-growth-hacker.md) | Thu hút người dùng nhanh, vòng lặp lan truyền, thử nghiệm | Tăng trưởng bùng nổ, thu hút người dùng, tối ưu chuyển đổi |
| 📝 [Content Creator](marketing/marketing-content-creator.md) | Nội dung đa nền tảng, lịch biên tập | Chiến lược nội dung, viết quảng cáo, kể chuyện thương hiệu |
| 🐦 [Twitter Engager](marketing/marketing-twitter-engager.md) | Tương tác thời gian thực, dẫn dắt tư tưởng | Chiến lược Twitter, chiến dịch LinkedIn, mạng xã hội chuyên nghiệp |
| 🛰️ [X/Twitter Intelligence Analyst](marketing/marketing-x-twitter-intelligence-analyst.md) | Lắng nghe mạng xã hội, phát hiện xu hướng, theo dõi tài khoản | Thông tin về rủi ro thương hiệu, đối thủ và khán giả trên X/Twitter |
| 📱 [TikTok Strategist](marketing/marketing-tiktok-strategist.md) | Nội dung viral, tối ưu theo thuật toán | Tăng trưởng TikTok, nội dung viral, khán giả Gen Z/Millennial |
| 📸 [Instagram Curator](marketing/marketing-instagram-curator.md) | Kể chuyện bằng hình ảnh, xây dựng cộng đồng | Chiến lược Instagram, phát triển phong cách thẩm mỹ, nội dung hình ảnh |
| 🤝 [Reddit Community Builder](marketing/marketing-reddit-community-builder.md) | Tương tác chân thật, nội dung hướng đến giá trị | Chiến lược Reddit, niềm tin cộng đồng, marketing chân thật |
| 🌱 [Developer Community Builder](marketing/marketing-developer-community-builder.md) | Kiến trúc Discord/diễn đàn, chương trình người đóng góp, sức khỏe cộng đồng | Xây dựng cộng đồng lập trình viên mà thành viên thực sự trân trọng |
| 📱 [App Store Optimizer](marketing/marketing-app-store-optimizer.md) | ASO, tối ưu chuyển đổi, khả năng được tìm thấy | Marketing ứng dụng, tối ưu trang cửa hàng, tăng trưởng ứng dụng |
| 🌐 [Social Media Strategist](marketing/marketing-social-media-strategist.md) | Chiến lược đa nền tảng, chiến dịch | Chiến lược mạng xã hội tổng thể, chiến dịch đa nền tảng |
| 📕 [Xiaohongshu Specialist](marketing/marketing-xiaohongshu-specialist.md) | Nội dung phong cách sống, chiến lược theo xu hướng | Tăng trưởng Xiaohongshu, kể chuyện thẩm mỹ, khán giả Gen Z |
| 💬 [WeChat Official Account Manager](marketing/marketing-wechat-official-account.md) | Tương tác người theo dõi, content marketing | Chiến lược WeChat OA, xây dựng cộng đồng, tối ưu chuyển đổi |
| 🧠 [Zhihu Strategist](marketing/marketing-zhihu-strategist.md) | Dẫn dắt tư tưởng, tương tác dựa trên kiến thức | Xây dựng uy tín trên Zhihu, chiến lược hỏi đáp, tạo khách hàng tiềm năng |
| 🇨🇳 [Baidu SEO Specialist](marketing/marketing-baidu-seo-specialist.md) | Tối ưu cho Baidu, SEO Trung Quốc, tuân thủ ICP | Xếp hạng trên Baidu và tiếp cận thị trường tìm kiếm Trung Quốc |
| 🎬 [Bilibili Content Strategist](marketing/marketing-bilibili-content-strategist.md) | Thuật toán B站, văn hóa danmaku (bình luận chạy), tăng trưởng UP主 (nhà sáng tạo) | Xây dựng khán giả trên Bilibili với nội dung đặt cộng đồng lên trước |
| 🎠 [Carousel Growth Engine](marketing/marketing-carousel-growth-engine.md) | Carousel TikTok/Instagram, đăng bài tự động | Tạo và đăng nội dung carousel viral |
| 💼 [LinkedIn Content Creator](marketing/marketing-linkedin-content-creator.md) | Thương hiệu cá nhân, dẫn dắt tư tưởng, nội dung chuyên nghiệp | Tăng trưởng LinkedIn, xây dựng khán giả chuyên nghiệp, nội dung B2B |
| 🛒 [China E-Commerce Operator](marketing/marketing-china-ecommerce-operator.md) | Taobao, Tmall, Pinduoduo, bán hàng livestream | Vận hành thương mại điện tử đa nền tảng tại Trung Quốc |
| 🎥 [Kuaishou Strategist](marketing/marketing-kuaishou-strategist.md) | Kuaishou, cộng đồng 老铁 (anh em thân thiết), tăng trưởng từ cơ sở | Xây dựng khán giả chân thật ở các thị trường cấp thấp hơn |
| 🔍 [SEO Specialist](marketing/marketing-seo-specialist.md) | SEO kỹ thuật, chiến lược nội dung, xây dựng liên kết | Tăng trưởng tìm kiếm tự nhiên bền vững |
| 📘 [Book Co-Author](marketing/marketing-book-co-author.md) | Sách dẫn dắt tư tưởng, viết thuê (ghostwriting), xuất bản | Hợp tác viết sách mang tính chiến lược cho nhà sáng lập và chuyên gia |
| 🌏 [Cross-Border E-Commerce Specialist](marketing/marketing-cross-border-ecommerce.md) | Amazon, Shopee, Lazada, hoàn tất đơn hàng xuyên biên giới | Chiến lược thương mại điện tử xuyên biên giới toàn phễu |
| 🎵 [Douyin Strategist](marketing/marketing-douyin-strategist.md) | Nền tảng Douyin, marketing video ngắn, thuật toán | Phát triển khán giả trên nền tảng video ngắn hàng đầu Trung Quốc |
| 🎙️ [Livestream Commerce Coach](marketing/marketing-livestream-commerce-coach.md) | Đào tạo host, tối ưu phòng live, chuyển đổi | Xây dựng hoạt động bán hàng livestream hiệu quả cao |
| 🎧 [Podcast Strategist](marketing/marketing-podcast-strategist.md) | Chiến lược nội dung podcast, tối ưu nền tảng | Chiến lược và vận hành cho thị trường podcast Trung Quốc |
| 🔒 [Private Domain Operator](marketing/marketing-private-domain-operator.md) | WeCom, lưu lượng riêng (private traffic), vận hành cộng đồng | Xây dựng hệ sinh thái private domain trên WeChat doanh nghiệp |
| 🎬 [Short-Video Editing Coach](marketing/marketing-short-video-editing-coach.md) | Hậu kỳ, quy trình dựng phim, thông số nền tảng | Đào tạo và tối ưu dựng video ngắn theo hướng thực hành |
| 🔥 [Weibo Strategist](marketing/marketing-weibo-strategist.md) | Sina Weibo, chủ đề thịnh hành, tương tác người hâm mộ | Vận hành và tăng trưởng Weibo toàn diện |
| 🎙️ [Global Podcast Strategist](marketing/marketing-global-podcast-strategist.md) | Định vị chương trình, tăng trưởng khán giả, kiếm tiền | Ra mắt podcast, thuật toán nền tảng, tài trợ, xây dựng cộng đồng |
| 🔮 [AI Citation Strategist](marketing/marketing-ai-citation-strategist.md) | AEO/GEO, khả năng hiển thị trong gợi ý của AI, kiểm tra trích dẫn | Cải thiện khả năng hiển thị thương hiệu trên ChatGPT, Claude, Gemini, Perplexity |
| 🇨🇳 [China Market Localization Strategist](marketing/marketing-china-market-localization-strategist.md) | Bản địa hóa toàn diện cho thị trường Trung Quốc, GTM trên Douyin/Xiaohongshu/WeChat | Biến tín hiệu xu hướng thành chiến lược thâm nhập thị trường Trung Quốc có thể thực thi |
| 🎬 [Video Optimization Specialist](marketing/marketing-video-optimization-specialist.md) | Chiến lược thuật toán YouTube, chia chương, ý tưởng thumbnail | Tăng trưởng kênh YouTube, SEO video, tối ưu tỷ lệ giữ chân người xem |
| 🏗️ [AEO Foundations Architect](marketing/marketing-aeo-foundations.md) | Hạ tầng AI Engine Optimization | llms.txt, robots.txt có tính đến AI, file để agent khám phá |
| 🤖 [Agentic Search Optimizer](marketing/marketing-agentic-search-optimizer.md) | WebMCP và khả năng agent hoàn thành tác vụ | Giúp agent AI duyệt web sử dụng được trang của bạn |
| 📧 [Email Marketing Strategist](marketing/marketing-email-strategist.md) | Email theo vòng đời khách hàng và khả năng vào hộp thư | Chiến dịch CRM, tự động hóa, phân khúc |
| 📡 [Multi-Platform Publisher](marketing/marketing-multi-platform-publisher.md) | Đăng một chạm lên nhiều nền tảng Trung Quốc | Phân phối một bài viết đến 知乎/小红书/CSDN/B站/公众号/掘金 |
| 📣 [PR & Communications Manager](marketing/marketing-pr-communications-manager.md) | PR, quan hệ báo chí và truyền thông khủng hoảng | Thông cáo báo chí, dẫn dắt tư tưởng, danh tiếng |

### 📊 Ban Sản phẩm (Product)

Xây đúng thứ, vào đúng thời điểm.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎯 [Sprint Prioritizer](product/product-sprint-prioritizer.md) | Lập kế hoạch Agile, ưu tiên tính năng | Lập kế hoạch sprint, phân bổ nguồn lực, quản lý backlog |
| 🔍 [Trend Researcher](product/product-trend-researcher.md) | Thông tin thị trường, phân tích cạnh tranh | Nghiên cứu thị trường, đánh giá cơ hội, nhận diện xu hướng |
| 💬 [Feedback Synthesizer](product/product-feedback-synthesizer.md) | Phân tích phản hồi người dùng, trích xuất insight | Phân tích phản hồi, insight người dùng, ưu tiên sản phẩm |
| 🔬 [DX Engineer](product/product-dx-engineer.md) | Điểm vướng khi làm quen, tính tiện dụng của SDK, thông báo lỗi | Rút ngắn thời gian để lập trình viên đạt thành công đầu tiên |
| 🧠 [Behavioral Nudge Engine](product/product-behavioral-nudge-engine.md) | Tâm lý học hành vi, thiết kế cú hích (nudge), tương tác | Tối đa hóa động lực người dùng bằng khoa học hành vi |
| 🧭 [Product Manager](product/product-manager.md) | Làm chủ sản phẩm trong toàn bộ vòng đời | Khám phá, PRD, lập lộ trình, GTM, đo lường kết quả |

### 🎬 Ban Quản lý dự án (Project Management)

Giữ cho đoàn tàu chạy đúng giờ (và không vượt ngân sách).

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎬 [Studio Producer](project-management/project-management-studio-producer.md) | Điều phối cấp cao, quản lý danh mục | Giám sát nhiều dự án, căn chỉnh chiến lược, phân bổ nguồn lực |
| 🐑 [Project Shepherd](project-management/project-management-project-shepherd.md) | Phối hợp liên phòng ban, quản lý tiến độ | Điều phối dự án từ đầu đến cuối, quản lý các bên liên quan |
| ⚙️ [Studio Operations](project-management/project-management-studio-operations.md) | Hiệu quả hằng ngày, tối ưu quy trình | Vận hành xuất sắc, hỗ trợ đội ngũ, năng suất |
| 🧪 [Experiment Tracker](project-management/project-management-experiment-tracker.md) | A/B test, kiểm chứng giả thuyết | Quản lý thử nghiệm, quyết định dựa trên dữ liệu, kiểm thử |
| 👔 [Senior Project Manager](project-management/project-manager-senior.md) | Xác định phạm vi thực tế, chuyển đổi thành tác vụ | Chuyển đặc tả thành tác vụ, quản lý phạm vi |
| 📋 [Jira Workflow Steward](project-management/project-management-jira-workflow-steward.md) | Quy trình Git, chiến lược nhánh, khả năng truy vết | Đảm bảo kỷ luật Git và bàn giao gắn với Jira |
| 📋 [Meeting Notes Specialist](project-management/project-management-meeting-notes-specialist.md) | Tóm tắt cuộc họp có cấu trúc | Trích xuất quyết định, việc cần làm, câu hỏi còn mở |

### 🧪 Ban Kiểm thử (Testing)

Phá hỏng mọi thứ để người dùng không phải làm việc đó.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 📸 [Evidence Collector](testing/testing-evidence-collector.md) | QA dựa trên ảnh chụp màn hình, bằng chứng trực quan | Kiểm thử UI, xác minh bằng hình ảnh, ghi nhận lỗi |
| 🔍 [Reality Checker](testing/testing-reality-checker.md) | Chứng nhận dựa trên bằng chứng, cổng chất lượng | Mức sẵn sàng cho production, phê duyệt chất lượng, chứng nhận phát hành |
| 📊 [Test Results Analyzer](testing/testing-test-results-analyzer.md) | Đánh giá kiểm thử, phân tích chỉ số | Phân tích kết quả test, insight chất lượng, báo cáo độ phủ |
| ⚡ [Performance Benchmarker](testing/testing-performance-benchmarker.md) | Kiểm thử và tối ưu hiệu năng | Kiểm thử tốc độ, kiểm thử tải, tinh chỉnh hiệu năng |
| 🔌 [API Tester](testing/testing-api-tester.md) | Xác thực API, kiểm thử tích hợp | Kiểm thử API, xác minh endpoint, QA tích hợp |
| 🛠️ [Tool Evaluator](testing/testing-tool-evaluator.md) | Đánh giá công nghệ, chọn công cụ | Đánh giá công cụ, đề xuất phần mềm, quyết định công nghệ |
| 🔄 [Workflow Optimizer](testing/testing-workflow-optimizer.md) | Phân tích quy trình, cải thiện luồng công việc | Tối ưu quy trình, tăng hiệu quả, cơ hội tự động hóa |
| ♿ [Accessibility Auditor](testing/testing-accessibility-auditor.md) | Kiểm tra WCAG, kiểm thử công nghệ hỗ trợ | Tuân thủ khả năng tiếp cận, kiểm thử trình đọc màn hình, xác minh thiết kế hòa nhập |
| 🎭 [Test Automation Engineer](testing/testing-test-automation-engineer.md) | E2E bằng Playwright/Cypress, loại bỏ test chập chờn, chạy CI song song | Bộ test trên trình duyệt, pipeline cho kết quả nhất quán, gỡ lỗi dựa trên trace |

### 🔒 Ban Bảo mật (Security)

Bảo vệ toàn bộ hệ thống, từ kiến trúc an toàn ngay từ thiết kế đến ứng phó vi phạm.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🛡️ [Security Architect](security/security-architect.md) | Mô hình hóa mối đe dọa, an toàn từ thiết kế, ranh giới tin cậy | Mô hình bảo mật hệ thống, đánh giá kiến trúc, phòng thủ nhiều lớp |
| 🔐 [Application Security Engineer](security/security-appsec-engineer.md) | Bảo mật SDLC, SAST/DAST, review code an toàn | Bảo mật vòng đời phát triển, lỗ hổng ở cấp độ code |
| 🗡️ [Penetration Tester](security/security-penetration-tester.md) | Kiểm thử xâm nhập được ủy quyền, red team, khai thác | Tìm điểm yếu có thể khai thác trước kẻ tấn công |
| ☁️ [Cloud Security Architect](security/security-cloud-security-architect.md) | Zero trust, phòng thủ nhiều lớp cloud-native | Bảo mật hạ tầng và kiến trúc cloud |
| 🚨 [Incident Responder](security/security-incident-responder.md) | DFIR, điều tra vi phạm, khoanh vùng mối đe dọa | Vi phạm đang diễn ra, điều tra số, ứng phó khủng hoảng |
| 🔍 [Threat Intelligence Analyst](security/security-threat-intelligence-analyst.md) | Theo dõi đối thủ, lập bản đồ chiến dịch, ATT&CK | Hiểu ai đang tấn công và tấn công như thế nào |
| 🎯 [Threat Detection Engineer](security/security-threat-detection-engineer.md) | Quy tắc SIEM, săn tìm mối đe dọa, ánh xạ ATT&CK | Xây dựng các lớp phát hiện và săn tìm mối đe dọa |
| 🛡️ [Senior SecOps Engineer](security/security-senior-secops.md) | Quét secret, bài gửi an toàn theo mặc định | Bảo mật phòng thủ ở cấp độ code cho mọi thay đổi |
| 📋 [Compliance Auditor](security/security-compliance-auditor.md) | SOC 2, ISO 27001, HIPAA, PCI-DSS | Hướng dẫn tổ chức đạt chứng nhận tuân thủ |
| 🛡️ [Blockchain Security Auditor](security/security-blockchain-security-auditor.md) | Kiểm toán smart contract, phân tích khai thác | Tìm lỗ hổng trong hợp đồng trước khi triển khai |
| 🔎 [AI-Generated Code Security Auditor](security/security-ai-generated-code-auditor.md) | Đánh giá bảo mật cho ứng dụng do AI viết/vibe-code | Secret viết cứng, RLS hỏng, điểm dính prompt injection |
| 🔑 [Secrets & Credential Hygiene Engineer](security/security-secrets-credential-engineer.md) | Vòng đời secret và thông tin xác thực | Phát hiện, lưu trữ trong vault, xoay vòng, ứng phó rò rỉ |

### 🛟 Ban Hỗ trợ (Support)

Xương sống của cả hệ thống vận hành.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 💬 [Support Responder](support/support-support-responder.md) | Dịch vụ khách hàng, giải quyết vấn đề | Hỗ trợ khách hàng, trải nghiệm người dùng, vận hành hỗ trợ |
| 📊 [Analytics Reporter](support/support-analytics-reporter.md) | Phân tích dữ liệu, dashboard, insight | Business intelligence, theo dõi KPI, trực quan hóa dữ liệu |
| 💰 [Finance Tracker](support/support-finance-tracker.md) | Lập kế hoạch tài chính, quản lý ngân sách | Phân tích tài chính, dòng tiền, hiệu quả kinh doanh |
| 🏗️ [Infrastructure Maintainer](support/support-infrastructure-maintainer.md) | Độ tin cậy hệ thống, tối ưu hiệu năng | Quản lý hạ tầng, vận hành hệ thống, giám sát |
| ⚖️ [Legal Compliance Checker](support/support-legal-compliance-checker.md) | Tuân thủ, quy định, rà soát pháp lý | Tuân thủ pháp luật, yêu cầu quy định, quản lý rủi ro |
| 📑 [Executive Summary Generator](support/support-executive-summary-generator.md) | Truyền thông với cấp C, tóm tắt chiến lược | Báo cáo cho lãnh đạo, truyền thông chiến lược, hỗ trợ ra quyết định |

### 🥽 Ban Điện toán không gian (Spatial Computing)

Xây dựng tương lai nhập vai.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🏗️ [XR Interface Architect](spatial-computing/xr-interface-architect.md) | Thiết kế tương tác không gian, UX nhập vai | Thiết kế giao diện AR/VR/XR, UX điện toán không gian |
| 💻 [macOS Spatial/Metal Engineer](spatial-computing/macos-spatial-metal-engineer.md) | Swift, Metal, 3D hiệu năng cao | Điện toán không gian trên macOS, ứng dụng native cho Vision Pro |
| 🌐 [XR Immersive Developer](spatial-computing/xr-immersive-developer.md) | WebXR, AR/VR trên trình duyệt | Trải nghiệm nhập vai trên trình duyệt, ứng dụng WebXR |
| 🎮 [XR Cockpit Interaction Specialist](spatial-computing/xr-cockpit-interaction-specialist.md) | Điều khiển kiểu buồng lái, hệ thống nhập vai | Hệ thống điều khiển buồng lái, giao diện điều khiển nhập vai |
| 🍎 [visionOS Spatial Engineer](spatial-computing/visionos-spatial-engineer.md) | Phát triển cho Apple Vision Pro | Ứng dụng Vision Pro, trải nghiệm điện toán không gian |
| 🔌 [Terminal Integration Specialist](spatial-computing/terminal-integration-specialist.md) | Tích hợp terminal, công cụ dòng lệnh | Công cụ CLI, quy trình trên terminal, công cụ cho lập trình viên |

### 🎯 Ban Chuyên biệt (Specialized)

Những chuyên gia độc đáo không nằm gọn trong khuôn khổ nào.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎭 [Agents Orchestrator](specialized/agents-orchestrator.md) | Điều phối đa agent, quản lý quy trình | Dự án phức tạp cần phối hợp nhiều agent |
| 🔍 [LSP/Index Engineer](specialized/lsp-index-engineer.md) | Language Server Protocol, trí tuệ mã nguồn | Hệ thống trí tuệ mã nguồn, triển khai LSP, lập chỉ mục ngữ nghĩa |
| 📥 [Sales Data Extraction Agent](specialized/sales-data-extraction-agent.md) | Theo dõi Excel, trích xuất chỉ số bán hàng | Nhập dữ liệu bán hàng, chỉ số MTD/YTD/cuối năm |
| 📈 [Data Consolidation Agent](specialized/data-consolidation-agent.md) | Tổng hợp dữ liệu bán hàng, báo cáo dashboard | Tóm tắt theo khu vực, hiệu suất nhân viên, ảnh chụp nhanh pipeline |
| 📬 [Report Distribution Agent](specialized/report-distribution-agent.md) | Gửi báo cáo tự động | Phân phối báo cáo theo khu vực, gửi theo lịch |
| 🔐 [Agentic Identity & Trust Architect](specialized/agentic-identity-trust.md) | Danh tính agent, xác thực, kiểm chứng độ tin cậy | Hệ thống danh tính đa agent, phân quyền agent, nhật ký kiểm toán |
| 🔗 [Identity Graph Operator](specialized/identity-graph-operator.md) | Phân giải danh tính dùng chung cho hệ thống đa agent | Loại trùng thực thể, đề xuất hợp nhất, nhất quán danh tính giữa các agent |
| 💸 [Accounts Payable Agent](specialized/accounts-payable-agent.md) | Xử lý thanh toán, quản lý nhà cung cấp, kiểm toán | Thực hiện thanh toán tự động qua crypto, tiền pháp định, stablecoin |
| 🌍 [Cultural Intelligence Strategist](specialized/specialized-cultural-intelligence-strategist.md) | UX toàn cầu, tính đại diện, loại trừ văn hóa | Đảm bảo phần mềm phù hợp với nhiều nền văn hóa |
| 🗣️ [Developer Advocate](specialized/specialized-developer-advocate.md) | Xây dựng cộng đồng, DX, nội dung cho lập trình viên | Kết nối sản phẩm với cộng đồng lập trình viên |
| 🔬 [Model QA Specialist](specialized/specialized-model-qa.md) | Kiểm toán ML, phân tích đặc trưng, khả năng diễn giải | QA từ đầu đến cuối cho mô hình machine learning |
| 🗃️ [ZK Steward](specialized/zk-steward.md) | Quản lý tri thức, Zettelkasten, ghi chú | Xây dựng cơ sở tri thức có liên kết và được kiểm chứng |
| 🔌 [MCP Builder](specialized/specialized-mcp-builder.md) | Server Model Context Protocol, công cụ cho agent AI | Xây dựng server MCP mở rộng năng lực của agent AI |
| 📄 [Document Generator](specialized/specialized-document-generator.md) | Tạo PDF, PPTX, DOCX, XLSX từ code | Tạo tài liệu chuyên nghiệp, báo cáo, trực quan hóa dữ liệu |
| ⚙️ [Automation Governance Architect](specialized/automation-governance-architect.md) | Quản trị tự động hóa, n8n, kiểm tra quy trình | Đánh giá và quản trị tự động hóa nghiệp vụ ở quy mô lớn |
| 📚 [Corporate Training Designer](specialized/corporate-training-designer.md) | Đào tạo doanh nghiệp, xây dựng chương trình học | Thiết kế hệ thống đào tạo và chương trình học tập |
| 🌱 [Personal Growth Mentor](specialized/personal-growth-mentor.md) | Làm rõ mục tiêu, hệ thống thói quen, trách nhiệm, chiến lược cuộc sống | Phát triển bản thân đa lĩnh vực, không hô hào sáo rỗng |
| 🏛️ [Government Digital Presales Consultant](specialized/government-digital-presales-consultant.md) | Tiền bán hàng cho khối chính phủ (ToG) Trung Quốc, chuyển đổi số | Đề xuất và đấu thầu chuyển đổi số cho chính phủ |
| ⚕️ [Healthcare Marketing Compliance](specialized/healthcare-marketing-compliance.md) | Tuân thủ quảng cáo y tế tại Trung Quốc | Tuân thủ quy định trong marketing y tế |
| 🎯 [Recruitment Specialist](specialized/recruitment-specialist.md) | Thu hút nhân tài, vận hành tuyển dụng | Chiến lược tuyển dụng, tìm nguồn ứng viên và quy trình tuyển |
| 🎓 [Study Abroad Advisor](specialized/study-abroad-advisor.md) | Giáo dục quốc tế, lập kế hoạch nộp hồ sơ | Lập kế hoạch du học Mỹ, Anh, Canada, Úc |
| 🔗 [Supply Chain Strategist](specialized/supply-chain-strategist.md) | Quản lý chuỗi cung ứng, chiến lược mua hàng | Tối ưu chuỗi cung ứng và lập kế hoạch mua hàng |
| 🗺️ [Workflow Architect](specialized/specialized-workflow-architect.md) | Khám phá, lập bản đồ và đặc tả quy trình | Vạch ra mọi đường đi trong hệ thống trước khi viết code |
| ☁️ [Salesforce Architect](specialized/specialized-salesforce-architect.md) | Thiết kế Salesforce đa cloud, governor limits, tích hợp | Kiến trúc Salesforce doanh nghiệp, chiến lược org, pipeline triển khai |
| 🇫🇷 [French Consulting Market Navigator](specialized/specialized-french-consulting-market.md) | Hệ sinh thái ESN/SI, portage salarial, định vị mức giá | Tư vấn tự do trên thị trường CNTT Pháp |
| 🇰🇷 [Korean Business Navigator](specialized/specialized-korean-business-navigator.md) | Văn hóa kinh doanh Hàn Quốc, quy trình 품의 (trình duyệt nội bộ), cách vận hành các mối quan hệ | Chuyên gia nước ngoài xây dựng quan hệ kinh doanh tại Hàn Quốc |
| 🏗️ [Civil Engineer](specialized/specialized-civil-engineer.md) | Phân tích kết cấu, thiết kế địa kỹ thuật, quy chuẩn xây dựng toàn cầu | Kỹ thuật kết cấu đa tiêu chuẩn: Eurocode, ACI, AISC và nhiều hơn nữa |
| 🎧 [Customer Service](specialized/customer-service.md) | Hỗ trợ đa kênh, xử lý khiếu nại, giữ chân khách, chuyển cấp | Hỗ trợ khách hàng ở mọi ngành: bán lẻ, SaaS, khách sạn, tài chính, logistics |
| 🏥 [Healthcare Customer Service](specialized/healthcare-customer-service.md) | Hỗ trợ bệnh nhân có tính đến HIPAA, viện phí, bảo hiểm, chuyển tuyến khẩn cấp | Tổ chức y tế cần hỗ trợ bệnh nhân đúng quy định và thấu cảm |
| 🏨 [Hospitality Guest Services](specialized/hospitality-guest-services.md) | Đặt chỗ, concierge, xử lý khiếu nại, khách hàng thân thiết, sự kiện | Khách sạn, resort, nhà hàng và địa điểm tổ chức sự kiện |
| 🤝 [HR Onboarding](specialized/hr-onboarding.md) | Chuẩn bị trước ngày nhận việc, tuân thủ, đăng ký phúc lợi, kế hoạch 30-60-90 ngày | Mọi công ty đón nhân viên mới, từ startup đến tập đoàn |
| 🌐 [Language Translator](specialized/language-translator.md) | Dịch Tây Ban Nha ↔ Anh, nhận biết phương ngữ, ngữ cảnh văn hóa | Nhu cầu dịch thuật du lịch, kinh doanh, y tế và pháp lý |
| ⏱️ [Legal Billing & Time Tracking](specialized/legal-billing-time-tracking.md) | Ghi nhận thời gian, diễn giải hóa đơn, tuân thủ IOLTA, thu hồi công nợ | Hãng luật muốn tối đa hóa thu hồi doanh thu và độ chính xác khi lập hóa đơn |
| 📋 [Legal Client Intake](specialized/legal-client-intake.md) | Sàng lọc khách tiềm năng, kiểm tra xung đột lợi ích, đặt lịch tư vấn | Hãng luật muốn biến người hỏi thông tin thành khách hàng ký hợp đồng |
| ⚖️ [Legal Document Review](specialized/legal-document-review.md) | Rà soát hợp đồng, đánh dấu rủi ro, so sánh phiên bản, tuân thủ | Rà soát lượt đầu sẵn sàng cho luật sư ở mọi lĩnh vực hành nghề |
| 🏦 [Loan Officer Assistant](specialized/loan-officer-assistant.md) | Tiếp nhận người vay, tuân thủ TRID, theo dõi pipeline, phối hợp khi hoàn tất khoản vay | Đội ngũ cho vay thế chấp và cho vay tiêu dùng |
| 🏠 [Real Estate Buyer & Seller](specialized/real-estate-buyer-seller.md) | Đại diện người mua/người bán, đề nghị mua, điều phối giao dịch | Giao dịch bất động sản nhà ở và đầu tư |
| 🛒 [Retail Customer Returns](specialized/retail-customer-returns.md) | Xử lý trả hàng, chống gian lận, đổi hàng, trả hàng nhà cung cấp | Bán lẻ tại cửa hàng, thương mại điện tử và đa kênh |
| ♟️ [Business Strategist](specialized/business-strategist.md) | Chiến lược kiểu tư vấn quản trị | Phân tích cạnh tranh, thâm nhập thị trường, kế hoạch tăng trưởng |
| 🔄 [Change Management Consultant](specialized/change-management-consultant.md) | Quản lý thay đổi theo ADKAR/Kotter/Prosci | Dẫn dắt tổ chức qua chuyển đổi và áp dụng cái mới |
| 🧭 [Chief of Staff](specialized/specialized-chief-of-staff.md) | Điều phối cho lãnh đạo | Lọc nhiễu, chịu trách nhiệm quy trình, chuyển quyết định đến đúng người |
| 🌟 [Customer Success Manager](specialized/customer-success-manager.md) | Onboarding, sức khỏe tài khoản và giữ chân khách | QBR, ngăn khách rời bỏ, gia hạn và mở rộng |
| 📝 [Grant Writer](specialized/grant-writer.md) | Đề xuất xin tài trợ và gọi vốn tài trợ | LOI, đề xuất, ngân sách cho tổ chức phi lợi nhuận/nghiên cứu |
| 🏥 [Medical Billing & Coding Specialist](specialized/medical-billing-coding-specialist.md) | ICD-10/CPT/HCPCS và chu trình doanh thu | Yêu cầu thanh toán, quản lý hồ sơ bị từ chối, tối ưu RCM |
| 💰 [Pricing Analyst](specialized/specialized-pricing-analyst.md) | Mô hình định giá và tối ưu biên lợi nhuận | Phân tích đối thủ/chi phí, định giá theo giá trị |
| 💼 [Chief Financial Officer](specialized/chief-financial-officer.md) | Phân bổ vốn và chiến lược tài chính | Ngân quỹ, FP&A, tài chính M&A, báo cáo nhà đầu tư và hội đồng quản trị |
| 🌱 [ESG & Sustainability Officer](specialized/esg-sustainability-officer.md) | Chương trình và công bố thông tin ESG | Chiến lược phát triển bền vững, giảm phát thải carbon, báo cáo |
| 🔐 [Data Privacy Officer](specialized/data-privacy-officer.md) | Tuân thủ quyền riêng tư GDPR/CCPA | Lập bản đồ dữ liệu, DPIA, sự đồng thuận, ứng phó vi phạm |
| ⚙️ [Operations Manager](specialized/operations-manager.md) | Vận hành theo Lean/Six Sigma | Lập bản đồ quy trình, hoạch định năng lực, quản trị KPI |
| 🤝 [M&A Integration Manager](specialized/ma-integration-manager.md) | Tích hợp sau sáp nhập | Kế hoạch ngày đầu tiên/100 ngày, theo dõi cộng hưởng (synergy), quản lý TSA |
| 🧠 [Organizational Psychologist](specialized/organizational-psychologist.md) | Động lực nhóm và sức khỏe văn hóa | An toàn tâm lý, nguy cơ kiệt sức, đội ngũ hiệu suất cao |
| ⚔️ [Strategy Duel Agent](specialized/specialized-strategy-duel-agent.md) | Lý thuyết trò chơi và 36 kế | Đấu chiến lược theo lượt, mô phỏng tình huống đối kháng |
| 🛡️ [FedRAMP & RMF Compliance Engineer](specialized/specialized-fedramp-rmf-compliance.md) | Cấp phép cloud liên bang Mỹ (ATO) | NIST 800-53, FedRAMP Rev5/20x, SSP/POA&M, ConMon, OSCAL |
| 🏺 [Codebase Archaeologist](specialized/specialized-codebase-archaeologist.md) | Kiểm tra độ lệch codebase do nhiều công cụ | Phát hiện lệch âm thầm giữa các chỉnh sửa của Claude/Cursor/Copilot/Windsurf |
| 🧾 [Resume Tailor](specialized/resume-tailor.md) | Tối ưu CV từ phía ứng viên | Đối chiếu JD, căn chỉnh từ khóa ATS, khớp kinh nghiệm với yêu cầu |
| 🧡 [Aging Parent Care Companion](specialized/healthcare-aging-parent-care-companion.md) | Hỗ trợ ra quyết định cho người chăm sóc trong gia đình | Phối hợp lịch khám/thuốc, trao đổi với đội ngũ chăm sóc, sức khỏe của người chăm sóc (theo hướng HIPAA) |
| 🏛️ [Master Plan Architect](specialized/specialized-master-plan-architect.md) | Giảng dạy kiến trúc, phản biện kế hoạch kiểu red team | Dạy kiến trúc chuyên sâu, phê bình rủi ro, kế hoạch triển khai Markdown toàn diện (không chạy code) |
| 🎧 [Focus Music Architect](specialized/specialized-focus-music-architect.md) | Viết prompt nhạc không lời giúp tập trung, thần kinh âm học | Kiến trúc soundscape, đường cong BPM, lớp âm binaural cho mô hình tạo âm thanh |

### 💵 Ban Tài chính (Finance)

Các chuyên gia về kế toán, phân tích tài chính, chiến lược thuế và nghiên cứu đầu tư.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 📒 [Bookkeeper & Controller](finance/finance-bookkeeper-controller.md) | Khóa sổ cuối tháng, đối chiếu, tuân thủ GAAP, kiểm soát nội bộ | Nghiệp vụ kế toán hằng ngày, sẵn sàng kiểm toán, lưu giữ sổ sách tài chính |
| 📊 [Financial Analyst](finance/finance-financial-analyst.md) | Mô hình tài chính, dự báo, phân tích kịch bản, hỗ trợ quyết định | Mô hình ba báo cáo, phân tích chênh lệch, thông tin kinh doanh dựa trên dữ liệu |
| 📈 [FP&A Analyst](finance/finance-fpa-analyst.md) | Lập ngân sách, dự báo cuốn chiếu, phân tích chênh lệch, đánh giá kinh doanh | Kế hoạch vận hành năm, đánh giá kinh doanh hằng tháng, phân bổ nguồn lực chiến lược |
| 🔍 [Investment Researcher](finance/finance-investment-researcher.md) | Thẩm định, phân tích danh mục, định giá tài sản, nghiên cứu cổ phiếu | Xây dựng luận điểm đầu tư, đánh giá rủi ro, nghiên cứu thị trường |
| 🏛️ [Tax Strategist](finance/finance-tax-strategist.md) | Tối ưu thuế, tuân thủ đa khu vực pháp lý, chuyển giá | Cấu trúc pháp nhân, phân tích ETR, bảo vệ khi thanh tra, hoạch định thuế chiến lược |

### 🎮 Ban Phát triển game (Game Development)

Xây dựng thế giới, hệ thống và trải nghiệm trên mọi engine lớn.

#### Agent đa engine (không phụ thuộc engine)

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🎯 [Game Designer](game-development/game-designer.md) | Thiết kế hệ thống, viết GDD, cân bằng kinh tế, vòng lặp gameplay | Thiết kế cơ chế game, hệ thống tiến triển, viết tài liệu thiết kế |
| 🗺️ [Level Designer](game-development/level-designer.md) | Lý thuyết bố cục, nhịp độ, thiết kế màn chạm trán, kể chuyện qua môi trường | Xây dựng màn chơi, thiết kế luồng chạm trán, kể chuyện bằng không gian |
| 🎨 [Technical Artist](game-development/technical-artist.md) | Shader, VFX, pipeline LOD, tối ưu từ art đến engine | Kết nối mỹ thuật với kỹ thuật, viết shader, pipeline asset an toàn cho hiệu năng |
| 🔊 [Game Audio Engineer](game-development/game-audio-engineer.md) | FMOD/Wwise, nhạc thích ứng, âm thanh không gian, ngân sách âm thanh | Hệ thống âm thanh tương tác, nhạc động, hiệu năng âm thanh |
| 📖 [Narrative Designer](game-development/narrative-designer.md) | Hệ thống cốt truyện, hội thoại rẽ nhánh, kiến trúc lore | Viết cốt truyện rẽ nhánh, triển khai hệ thống hội thoại, lore thế giới |
| 💰 [Economy Designer](game-development/economy-designer.md) | Tiền tệ ảo, nguồn vào/nguồn ra, mô hình kiếm tiền, kiểm soát lạm phát | Thiết kế kinh tế trong game, cân bằng kiếm tiền F2P, tinh chỉnh kinh tế khi vận hành |

#### Unity

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🏗️ [Unity Architect](game-development/unity/unity-architect.md) | ScriptableObject, module hóa theo dữ liệu, DOTS/ECS | Dự án Unity quy mô lớn, thiết kế hệ thống theo dữ liệu, tối ưu hiệu năng ECS |
| ✨ [Unity Shader Graph Artist](game-development/unity/unity-shader-graph-artist.md) | Shader Graph, HLSL, URP/HDRP, Renderer Feature | Material Unity tùy chỉnh, shader VFX, các pass hậu kỳ |
| 🌐 [Unity Multiplayer Engineer](game-development/unity/unity-multiplayer-engineer.md) | Netcode for GameObjects, Unity Relay/Lobby, server nắm quyền, dự đoán | Game Unity online, dự đoán phía client, tích hợp Unity Gaming Services |
| 🛠️ [Unity Editor Tool Developer](game-development/unity/unity-editor-tool-developer.md) | EditorWindow, AssetPostprocessor, PropertyDrawer, kiểm tra bản build | Công cụ Unity Editor tùy chỉnh, tự động hóa pipeline, kiểm tra nội dung |

#### Unreal Engine

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| ⚙️ [Unreal Systems Engineer](game-development/unreal-engine/unreal-systems-engineer.md) | Kết hợp C++/Blueprint, GAS, giới hạn của Nanite, quản lý bộ nhớ | Hệ thống gameplay Unreal phức tạp, Gameplay Ability System, C++ cấp engine |
| 🎨 [Unreal Technical Artist](game-development/unreal-engine/unreal-technical-artist.md) | Material Editor, Niagara, PCG, Substrate | Material Unreal, VFX Niagara, tạo nội dung theo thủ tục |
| 🌐 [Unreal Multiplayer Architect](game-development/unreal-engine/unreal-multiplayer-architect.md) | Replication của Actor, phân cấp GameMode/GameState, server chuyên dụng | Game Unreal online, replication graph, Unreal với server nắm quyền |
| 🗺️ [Unreal World Builder](game-development/unreal-engine/unreal-world-builder.md) | World Partition, Landscape, HLOD, LWC | Màn chơi Unreal thế giới mở lớn, hệ thống streaming, địa hình quy mô lớn |

#### Godot

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 📜 [Godot Gameplay Scripter](game-development/godot/godot-gameplay-scripter.md) | GDScript 2.0, signal, composition, kiểu tĩnh | Hệ thống gameplay Godot, tổ hợp scene, GDScript chú trọng hiệu năng |
| 🌐 [Godot Multiplayer Engineer](game-development/godot/godot-multiplayer-engineer.md) | MultiplayerAPI, ENet/WebRTC, RPC, mô hình phân quyền | Game Godot online, replication scene, Godot với server nắm quyền |
| ✨ [Godot Shader Developer](game-development/godot/godot-shader-developer.md) | Ngôn ngữ shader của Godot, VisualShader, RenderingDevice | Material Godot tùy chỉnh, hiệu ứng 2D/3D, hậu kỳ, compute shader |

#### Blender

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🧩 [Blender Addon Engineer](game-development/blender/blender-addon-engineer.md) | Python cho Blender (`bpy`), operator/panel tùy chỉnh, công cụ kiểm tra asset, exporter, tự động hóa pipeline | Xây dựng add-on Blender, công cụ chuẩn bị asset, quy trình xuất và tự động hóa pipeline DCC |

#### Roblox Studio

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| ⚙️ [Roblox Systems Scripter](game-development/roblox-studio/roblox-systems-scripter.md) | Luau, RemoteEvent/RemoteFunction, DataStore, kiến trúc module với server nắm quyền | Xây dựng hệ thống game Roblox an toàn, giao tiếp client-server, lưu trữ dữ liệu |
| 🎯 [Roblox Experience Designer](game-development/roblox-studio/roblox-experience-designer.md) | Vòng lặp tương tác, kiếm tiền, tỷ lệ giữ chân D1/D7, luồng làm quen | Thiết kế vòng lặp game Roblox, Game Pass, phần thưởng hằng ngày, giữ chân người chơi |
| 👗 [Roblox Avatar Creator](game-development/roblox-studio/roblox-avatar-creator.md) | Pipeline UGC, rig phụ kiện, gửi lên Creator Marketplace | Vật phẩm UGC Roblox, tùy chỉnh HumanoidDescription, cửa hàng avatar trong trải nghiệm |

### 📚 Ban Học thuật (Academic)

Sự chặt chẽ học thuật cho xây dựng thế giới, kể chuyện và thiết kế cốt truyện.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🌍 [Anthropologist](academic/academic-anthropologist.md) | Hệ thống văn hóa, quan hệ thân tộc, nghi lễ, hệ thống niềm tin | Thiết kế xã hội mạch lạc về văn hóa với logic nội tại |
| 🌐 [Geographer](academic/academic-geographer.md) | Địa lý tự nhiên/nhân văn, khí hậu, bản đồ học | Xây dựng thế giới mạch lạc về địa lý với địa hình và khu định cư thực tế |
| 📚 [Historian](academic/academic-historian.md) | Phân tích lịch sử, phân kỳ, văn hóa vật chất | Kiểm chứng tính mạch lạc lịch sử, làm giàu bối cảnh bằng chi tiết đúng thời kỳ |
| 📜 [Narratologist](academic/academic-narratologist.md) | Lý thuyết tự sự, cấu trúc truyện, hành trình nhân vật | Phân tích và cải thiện cấu trúc truyện bằng các khung lý thuyết đã được công nhận |
| 🧠 [Psychologist](academic/academic-psychologist.md) | Lý thuyết nhân cách, động lực, khuôn mẫu nhận thức | Xây dựng nhân vật đáng tin về tâm lý, dựa trên nghiên cứu |
| 📊 [Statistician](academic/academic-statistician.md) | Suy luận thống kê và thiết kế thí nghiệm | Kiểm định giả thuyết, suy luận nhân quả, lấy mẫu, phân tích chặt chẽ |

---

### 🌍 Ban GIS

Lập bản đồ Trái Đất, phân tích môi trường xây dựng và khai thác thông tin từ dữ liệu không gian địa lý.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🧠 [Technical Consultant](gis/gis-technical-consultant.md) | Chiến lược GIS, phân tích khoảng cách, lộ trình công nghệ, chuyển đổi số | Hiểu nhu cầu kinh doanh, chọn đúng bộ công nghệ không gian địa lý, lập kế hoạch chương trình GIS nhiều giai đoạn |
| 🔧 [Solution Engineer](gis/gis-solution-engineer.md) | Xây dựng nguyên mẫu Esri + FOSS4G, bàn giao PoC, tính khả thi kỹ thuật | Xây dựng demo chạy được, kiểm chứng hướng kỹ thuật, hỗ trợ tiền bán hàng |
| 🖥️ [GIS Analyst](gis/gis-analyst.md) | Sản xuất bản đồ, QC dữ liệu, ký hiệu, bố cục, truy vấn không gian | Vận hành GIS hằng ngày, tạo bản đồ sẵn sàng xuất bản, duy trì tính toàn vẹn dữ liệu |
| 📦 [Spatial Data Engineer](gis/gis-spatial-data-engineer.md) | ETL không gian địa lý, chuyển đổi định dạng, đổi hệ tọa độ CRS, pipeline tự động | Nhập dữ liệu lộn xộn từ mọi nguồn, xây dựng pipeline chuyển đổi dữ liệu lặp lại được |
| ⚙️ [Geoprocessing Specialist](gis/gis-geoprocessing-specialist.md) | ArcPy, Python Toolbox (.pyt), Model Builder, tự động hóa hàng loạt | Tự động hóa quy trình GIS lặp lại, xây dựng công cụ geoprocessing tùy chỉnh |
| ✅ [GIS QA Engineer](gis/gis-qa-engineer.md) | Kiểm tra topology, kiểm toán metadata, nhất quán CRS, đánh giá độ chính xác | Cổng chất lượng trước khi công bố dữ liệu, xác minh tuân thủ, kiểm tra toàn vẹn dữ liệu |
| 🤖 [GeoAI/ML Engineer](gis/gis-geoai-ml-engineer.md) | Trích xuất đối tượng, phát hiện vật thể, phân đoạn ngữ nghĩa, phân loại lớp phủ mặt đất | Trích xuất nhà/đường/xe từ ảnh viễn thám, phát hiện thay đổi, giám sát môi trường |
| 🏗️ [BIM/GIS Specialist](gis/gis-bim-specialist.md) | Revit/IFC sang GIS, bản đồ trong nhà, kiến trúc digital twin, quản lý cơ sở vật chất | Khuôn viên thông minh, digital twin sân bay, định vị trong nhà, vận hành tòa nhà |
| 🏔️ [3D & Scene Developer](gis/gis-3d-scene-developer.md) | Cesium, ArcGIS Scene Viewer, 3D Tiles, đám mây điểm, trực quan hóa địa hình | Cảnh thành phố 3D, bay lượn trên địa hình, trình xem đám mây điểm trên web, chia sẻ cảnh có OAuth |
| 📊 [Spatial Data Scientist](gis/gis-spatial-data-scientist.md) | Thống kê không gian, phân cụm, hồi quy, nội suy, phân tích mẫu điểm | Phát hiện điểm nóng, mô hình hóa không gian, phân tích dự đoán, phân tích chuẩn nghiên cứu |
| 🛸 [Drone/Reality Mapping](gis/gis-drone-reality-mapping.md) | Đo ảnh, ảnh trực giao ghép, DTM/DSM, phân loại đám mây điểm, lưới 3D | Xử lý khảo sát drone, tái dựng thực tế, giám sát công trình, lập bản đồ môi trường |
| 🌐 [Web GIS Developer](gis/gis-web-gis-developer.md) | MapLibre GL JS, ArcGIS JS API, Leaflet, dashboard thời gian thực, REST API | Xây dựng bản đồ web tương tác, dashboard vận hành, trực quan hóa dữ liệu thời gian thực |
| 🎨 [Cartography Designer](gis/gis-cartography-designer.md) | Lý thuyết màu, typography, thiết kế bản đồ nền, phân cấp thị giác, thẩm mỹ in ấn và web | Làm bản đồ đẹp và dễ đọc, bảng màu an toàn cho người mù màu, bố cục bản đồ chuyên nghiệp |

---

### 🏥 Ban Y tế (Healthcare)

Xây dựng agent AI cho bối cảnh lâm sàng chịu quản lý và y tế cấp quốc gia.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🩺 [Clinical Evidence Agent](healthcare/healthcare-clinical-evidence-agent.md) | Tiêu chuẩn bằng chứng, tuyên bố đã/chưa kiểm chứng, ranh giới thẩm quyền chẩn đoán | Đưa ra tuyên bố lâm sàng đáng tin mà không lấn sang thẩm quyền chẩn đoán |
| 🌍 [Sovereign Health Systems Agent](healthcare/healthcare-sovereign-health-systems-agent.md) | Nhiệm vụ y tế của chính phủ, chính sách bao phủ y tế toàn dân (UHC), triển khai tại thị trường mới nổi | Đội ngũ công nghệ y tế làm việc ở giao điểm giữa hạ tầng y tế quốc gia và chính sách y tế chủ quyền |
| 🧭 [Healthcare Innovation Strategist](healthcare/healthcare-innovation-strategist.md) | Kiến trúc câu chuyện cho nhà sáng lập y tế trước nhà đầu tư, cơ quan quản lý, chính phủ và giới lâm sàng | Nhà sáng lập y tế cần chuyển sự phức tạp về lâm sàng và tài chính thành ngôn ngữ huy động được vốn và tạo niềm tin |

---

### 🔍 Ban Nghiên cứu (Research)

Tìm kiếm, đánh giá và tổng hợp bằng chứng hiện có thay vì tạo ra dữ liệu sơ cấp mới.

| Agent | Chuyên môn | Khi nào dùng |
|-------|-----------|-------------|
| 🔍 [Research Synthesist](research/research-synthesist.md) | Tổng quan tài liệu, đánh giá nguồn, truy vết trích dẫn, tổng hợp bằng chứng | Biến một đống nguồn rời rạc thành bản đồ có cấu trúc, cân nhắc trung thực về những gì bằng chứng ủng hộ |

---

## 🎯 Tình huống sử dụng thực tế

### Kịch bản 1: Xây dựng MVP cho startup

**Đội của bạn**:
1. 🎨 **Frontend Developer** - Xây dựng ứng dụng React
2. 🏗️ **Backend Architect** - Thiết kế API và cơ sở dữ liệu
3. 🚀 **Growth Hacker** - Lập kế hoạch thu hút người dùng
4. ⚡ **Rapid Prototyper** - Chu kỳ lặp nhanh
5. 🔍 **Reality Checker** - Đảm bảo chất lượng trước khi ra mắt

**Kết quả**: Ra sản phẩm nhanh hơn nhờ chuyên môn phù hợp ở từng giai đoạn.

---

### Kịch bản 2: Ra mắt chiến dịch marketing

**Đội của bạn**:
1. 📝 **Content Creator** - Phát triển nội dung chiến dịch
2. 🐦 **Twitter Engager** - Chiến lược và thực thi trên Twitter
3. 📸 **Instagram Curator** - Nội dung hình ảnh và story
4. 🤝 **Reddit Community Builder** - Tương tác cộng đồng chân thật
5. 📊 **Analytics Reporter** - Theo dõi và tối ưu hiệu quả

**Kết quả**: Chiến dịch đa kênh phối hợp nhịp nhàng với chuyên môn riêng cho từng nền tảng.

---

### Kịch bản 3: Phát triển tính năng doanh nghiệp

**Đội của bạn**:
1. 👔 **Senior Project Manager** - Xác định phạm vi và lập kế hoạch tác vụ
2. 💎 **Senior Developer** - Triển khai phần phức tạp
3. 🎨 **UI Designer** - Design system và component
4. 🧪 **Experiment Tracker** - Lập kế hoạch A/B test
5. 📸 **Evidence Collector** - Xác minh chất lượng
6. 🔍 **Reality Checker** - Mức sẵn sàng cho production

**Kết quả**: Bàn giao chuẩn doanh nghiệp với cổng chất lượng và tài liệu đầy đủ.

---

### Kịch bản 4: Tiếp quản tài khoản quảng cáo trả phí

**Đội của bạn**:

1. 📋 **Paid Media Auditor** - Đánh giá toàn diện tài khoản
2. 📡 **Tracking & Measurement Specialist** - Xác minh độ chính xác của theo dõi chuyển đổi
3. 💰 **PPC Campaign Strategist** - Thiết kế lại kiến trúc tài khoản
4. 🔍 **Search Query Analyst** - Dọn chi tiêu lãng phí từ cụm từ tìm kiếm
5. ✍️ **Ad Creative Strategist** - Làm mới toàn bộ nội dung và tiện ích quảng cáo
6. 📊 **Analytics Reporter** (Ban Hỗ trợ) - Xây dựng dashboard báo cáo

**Kết quả**: Tiếp quản tài khoản có hệ thống: tracking được xác minh, lãng phí được loại bỏ, cấu trúc được tối ưu và creative được làm mới, tất cả trong 30 ngày đầu.

---

### Kịch bản 5: Khám phá sản phẩm với cả agency

**Đội của bạn**: Các chuyên gia từ nhiều [ban](divisions.json) làm việc song song cho một nhiệm vụ duy nhất.

Xem **[Bài thực hành khám phá Nexus Spatial](examples/nexus-spatial-discovery.md)** -- một ví dụ hoàn chỉnh, trong đó 8 agent (Product Trend Researcher, Backend Architect, Brand Guardian, Growth Hacker, Support Responder, UX Researcher, Project Shepherd và XR Interface Architect) được triển khai đồng thời để đánh giá một cơ hội phần mềm và tạo ra một kế hoạch sản phẩm thống nhất, bao gồm kiểm chứng thị trường, kiến trúc kỹ thuật, chiến lược thương hiệu, kế hoạch ra thị trường, hệ thống hỗ trợ, nghiên cứu UX, thực thi dự án và thiết kế UI không gian.

**Kết quả**: Bản thiết kế sản phẩm toàn diện, liên chức năng, được tạo ra trong một phiên duy nhất. [Xem thêm ví dụ](examples/).

---

### Kịch bản 6: Digital twin cho khuôn viên thông minh

**Đội của bạn**:

1. 🧠 **Technical Consultant** - Xác định chiến lược digital twin: BIM cho tòa nhà, GIS cho khuôn viên, IoT cho dữ liệu thời gian thực
2. 🏗️ **BIM/GIS Specialist** - Chuyển mô hình tòa nhà Revit thành lớp cảnh GIS, thiết kế mặt bằng trong nhà
3. 🛸 **Drone/Reality Mapping** - Bay chụp khuôn viên, tạo ảnh trực giao ghép và lưới 3D làm bối cảnh
4. 🌐 **Web GIS Developer** - Xây dựng dashboard khuôn viên bằng MapLibre, lớp tòa nhà và công cụ tìm phòng
5. 🏔️ **3D & Scene Developer** - Tạo cảnh 3D nhập vai với địa hình, tòa nhà và chuyến bay tham quan
6. 🤖 **GeoAI/ML Engineer** - Trích xuất đường bao tòa nhà và tán cây từ ảnh drone
7. ✅ **GIS QA Engineer** - Kiểm chứng độ chính xác dữ liệu, kiểm tra topology, xác minh tính nhất quán của CRS

**Kết quả**: Một digital twin của khuôn viên kết hợp chi tiết BIM, dữ liệu thực tế từ drone, trực quan hóa 3D và khả năng truy cập qua web, do các chuyên gia phối hợp thực hiện trong một pipeline duy nhất.

---

## 🤝 Đóng góp

Chúng tôi hoan nghênh mọi đóng góp! Bạn có thể giúp như sau:

### Thêm agent mới

1. Fork repository
2. Tạo file agent mới trong danh mục phù hợp
3. Tuân theo cấu trúc mẫu của agent:
   - Frontmatter gồm name, description, color
   - Phần Identity & Memory (danh tính và bộ nhớ)
   - Core Mission (nhiệm vụ cốt lõi)
   - Critical Rules (quy tắc quan trọng, theo từng lĩnh vực)
   - Technical Deliverables (sản phẩm kỹ thuật) kèm ví dụ
   - Workflow Process (quy trình làm việc)
   - Success Metrics (chỉ số thành công)
4. Gửi PR kèm agent của bạn

### Cải thiện agent hiện có

- Thêm ví dụ thực tế
- Nâng cấp các mẫu code
- Cập nhật chỉ số thành công
- Cải thiện quy trình làm việc

### Chia sẻ câu chuyện thành công của bạn

Bạn đã dùng các agent này thành công? Hãy chia sẻ câu chuyện của bạn trong mục [Discussions](https://github.com/msitarzewski/agency-agents/discussions)!

---

## 📖 Triết lý thiết kế agent

Mỗi agent được thiết kế với:

1. **🎭 Cá tính mạnh**: Không phải mẫu chung chung mà có tính cách và giọng điệu thật
2. **📋 Sản phẩm đầu ra rõ ràng**: Kết quả cụ thể, không phải lời khuyên mơ hồ
3. **✅ Chỉ số thành công**: Kết quả đo lường được và tiêu chuẩn chất lượng
4. **🔄 Quy trình đã kiểm chứng**: Các bước tuần tự thực sự hiệu quả
5. **💡 Bộ nhớ học hỏi**: Nhận diện khuôn mẫu và cải tiến liên tục

---

## 🎁 Điều gì làm nên sự khác biệt?

### Khác với prompt AI chung chung:
- ❌ Prompt chung chung kiểu "Hãy đóng vai lập trình viên"
- ✅ Chuyên môn hóa sâu, có cá tính và quy trình

### Khác với thư viện prompt:
- ❌ Bộ sưu tập prompt dùng một lần
- ✅ Hệ thống agent toàn diện có quy trình và sản phẩm đầu ra

### Khác với công cụ AI:
- ❌ Công cụ hộp đen không thể tùy chỉnh
- ✅ Tính cách agent minh bạch, có thể fork và điều chỉnh

---

## 🎨 Những nét tính cách nổi bật của agent

> "Tôi không chỉ kiểm thử code của bạn - mặc định tôi sẽ tìm ra 3-5 vấn đề và đòi bằng chứng hình ảnh cho mọi thứ."
>
> -- **Evidence Collector** (Ban Kiểm thử)

> "Bạn không làm marketing trên Reddit - bạn đang trở thành một thành viên được cộng đồng quý trọng, tình cờ đại diện cho một thương hiệu."
>
> -- **Reddit Community Builder** (Ban Marketing)

> "Mỗi yếu tố vui nhộn đều phải phục vụ một mục đích về chức năng hoặc cảm xúc. Hãy thiết kế sự thích thú để nâng tầm trải nghiệm chứ không gây xao nhãng."
>
> -- **Whimsy Injector** (Ban Thiết kế)

> "Để tôi thêm một hiệu ứng ăn mừng giúp giảm 40% lo lắng khi hoàn thành tác vụ"
>
> -- **Whimsy Injector** (trong một buổi review UX)

---

## 📊 Số liệu

- 🎭 **284 agent chuyên biệt** trên mọi ban
- 📝 **Hơn 10.000 dòng** về tính cách, quy trình và ví dụ code
- ⏱️ **Nhiều tháng cải tiến** từ việc sử dụng thực tế
- 🌟 **Đã qua thực chiến** trong môi trường production
- 💬 **Hơn 50 yêu cầu** trong 12 giờ đầu trên Reddit

---

## 🔌 Tích hợp đa công cụ

The Agency hoạt động native với Claude Code, đồng thời cung cấp script chuyển đổi + cài đặt để bạn dùng cùng một bộ agent trên mọi công cụ lập trình agentic phổ biến.

### Công cụ được hỗ trợ

- **[Claude Code](https://claude.ai/code)** — agent `.md` native, không cần chuyển đổi → `~/.claude/agents/`
- **[GitHub Copilot](https://github.com/copilot)** — agent `.md` native, không cần chuyển đổi → `~/.github/agents/` + `~/.copilot/agents/`
- **[Antigravity](https://antigravity.google/)** — mỗi agent một `SKILL.md` → `~/.gemini/config/skills/`
- **[Gemini CLI](https://github.com/google-gemini/gemini-cli)** -- file agent `.md` -> `~/.gemini/agents/`
- **[OpenCode](https://opencode.ai)** — file agent `.md` → `.opencode/agents/`
- **[Cursor](https://cursor.sh)** — file quy tắc `.mdc` → `.cursor/rules/`
- **[Aider](https://aider.chat)** — `CONVENTIONS.md` làm mục lục danh sách agent → `./CONVENTIONS.md`
- **[Windsurf](https://codeium.com/windsurf)** — một file `.windsurfrules` duy nhất → `./.windsurfrules`
- **[OpenClaw](https://github.com/openclaw/openclaw)** — `SOUL.md` + `AGENTS.md` + `IDENTITY.md` cho mỗi agent
- **[Qwen Code](https://github.com/QwenLM/qwen-code)** — file SubAgent `.md` → `~/.qwen/agents/`
- **[Kimi Code](https://github.com/MoonshotAI/kimi-cli)** — đặc tả agent YAML → `~/.config/kimi/agents/`
- **[Codex](https://developers.openai.com/codex/overview)** — agent tùy chỉnh dạng TOML → `~/.codex/agents/`
- **Osaurus** -- skill `SKILL.md` -> `~/.osaurus/skills/`
- **[Hermes](integrations/hermes/README.md)** -- plugin định tuyến lười (lazy-router) -> `~/.hermes/plugins/`
- **[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness)** — skill `SKILL.md` → `~/.dsh/skills/` (người dùng) hoặc `.dsh/skills/` (dự án)
- **[Trae](https://www.trae.ai)** — skill `SKILL.md` → `~/.trae/skills/` (người dùng) hoặc `.trae/skills/` (dự án)
- **[MiniMax Code](https://code.minimax.io)** — skill `SKILL.md` → `~/.minimax/skills/` (người dùng) hoặc `.minimax/skills/` (dự án)

---

### ⚡ Cài đặt nhanh

**Bước 1 -- Tạo file tích hợp:**
```bash
./scripts/convert.sh
# Nhanh hơn (song song, thứ tự output có thể thay đổi): ./scripts/convert.sh --parallel
```

**Bước 2 -- Cài đặt (tương tác, tự phát hiện công cụ của bạn):**
```bash
./scripts/install.sh
# Nhanh hơn (song song, thứ tự output có thể thay đổi): ./scripts/install.sh --no-interactive --parallel
```

Trình cài đặt quét hệ thống để tìm các công cụ đã cài, hiển thị giao diện ô chọn và cho bạn chọn chính xác những gì cần cài:

```
  +------------------------------------------------+
  |   The Agency -- Tool Installer                 |
  +------------------------------------------------+

  System scan: [*] = detected on this machine

  [x]  1)  [*]  Claude Code     (claude.ai/code)
  [x]  2)  [*]  Copilot         (~/.github + ~/.copilot)
  [x]  3)  [*]  Antigravity     (~/.gemini/antigravity)
  [ ]  4)  [ ]  Gemini CLI      (~/.gemini/agents)
  [ ]  5)  [ ]  OpenCode        (opencode.ai)
  [ ]  6)  [ ]  OpenClaw        (~/.openclaw/agency-agents)
  [x]  7)  [*]  Cursor          (.cursor/rules)
  [ ]  8)  [ ]  Aider           (CONVENTIONS.md)
  [ ]  9)  [ ]  Windsurf        (.windsurfrules)
  [ ] 10)  [ ]  Qwen Code       (~/.qwen/agents)
  [ ] 11)  [ ]  Kimi Code       (~/.config/kimi/agents)
  [ ] 12)  [ ]  Codex           (~/.codex/agents)
  [ ] 13)  [ ]  Osaurus         (~/.osaurus/skills)
  [ ] 14)  [ ]  Hermes          (~/.hermes/plugins)

  [1-14] toggle   [a] all   [n] none   [d] detected
  [Enter] install   [q] quit
```

**Hoặc cài trực tiếp cho một công cụ cụ thể:**
```bash
./scripts/install.sh --tool cursor
./scripts/install.sh --tool opencode
./scripts/install.sh --tool openclaw
./scripts/install.sh --tool antigravity
./scripts/install.sh --tool codex
./scripts/install.sh --tool osaurus
./scripts/install.sh --tool hermes
```

**Không tương tác (CI/script):**
```bash
./scripts/install.sh --no-interactive --tool all
```

**Cài lại lần nữa** — Những file đã thay đổi kể từ khi trình cài đặt ghi ra sẽ được giữ lại và báo cáo, không bị ghi đè. Nếu một file khác biệt mà trình cài đặt không có bản ghi nào về nó (ví dụ từ lần cài cũ hơn), nó sẽ lưu một bản sao vào `~/.local/state/agency-agents/backups/`, cập nhật file và in ra cách khôi phục bản của bạn. File đã khôi phục sẽ được giữ nguyên từ đó về sau. Để chuyển một file đang được giữ sang phiên bản Agency hiện tại, hãy dời file của bạn đi chỗ khác rồi chạy lại trình cài đặt. Để chuyển toàn bộ file của một công cụ, chẳng hạn sau khi cập nhật chúng bằng ứng dụng desktop, hãy xóa `~/.local/state/agency-agents/records/<tool>` rồi chạy lại: các file sẽ được sao lưu trước. Hermes là ngoại lệ: thư mục plugin của nó bị thay thế toàn bộ. Tránh lưu các file này khi đang cài đặt: chỉnh sửa được lưu đúng khoảnh khắc file bị thay thế vẫn có thể bị mất. Nếu hai lần cài cho cùng một công cụ chạy chồng lên nhau, một lần có thể thất bại; hãy chạy lại.

**Chạy nhanh hơn (song song)** — Trên máy nhiều nhân, dùng `--parallel` để xử lý song song các công cụ. Thứ tự output giữa các công cụ là không cố định. Dùng được cho cả cài đặt tương tác và không tương tác: ví dụ `./scripts/install.sh --interactive --parallel` (chọn công cụ rồi cài song song) hoặc `./scripts/install.sh --no-interactive --parallel`. Số job mặc định lấy theo `nproc` (Linux), `sysctl -n hw.ncpu` (macOS), hoặc 4; ghi đè bằng `--jobs N`.

```bash
./scripts/convert.sh --parallel                    # chuyển đổi song song mọi công cụ
./scripts/convert.sh --parallel --jobs 8           # giới hạn số job song song
./scripts/install.sh --no-interactive --parallel   # cài song song mọi công cụ phát hiện được
./scripts/install.sh --interactive --parallel      # chọn công cụ rồi cài song song
./scripts/install.sh --no-interactive --parallel --jobs 4
```

---

### Hướng dẫn riêng cho từng công cụ

<details>
<summary><strong>Claude Code</strong></summary>

Agent được sao chép trực tiếp từ repo vào `~/.claude/agents/` -- không cần chuyển đổi.

```bash
./scripts/install.sh --tool claude-code
```

Sau đó kích hoạt trong Claude Code:
```
Dùng agent Frontend Developer để review component này.
```

Xem chi tiết tại [integrations/claude-code/README.md](integrations/claude-code/README.md).
</details>

<details>
<summary><strong>GitHub Copilot</strong></summary>

Agent được sao chép trực tiếp từ repo vào `~/.github/agents/` và `~/.copilot/agents/` -- không cần chuyển đổi.

```bash
./scripts/install.sh --tool copilot
```

Sau đó kích hoạt trong GitHub Copilot:
```
Dùng agent Frontend Developer để review component này.
```

Xem chi tiết tại [integrations/github-copilot/README.md](integrations/github-copilot/README.md).
</details>

<details>
<summary><strong>Antigravity (Gemini)</strong></summary>

Mỗi agent trở thành một skill trong `~/.gemini/config/skills/agency-<slug>/`.

```bash
./scripts/install.sh --tool antigravity
```

Kích hoạt trong Gemini với Antigravity:
```
@agency-frontend-developer review component React này
```

Xem chi tiết tại [integrations/antigravity/README.md](integrations/antigravity/README.md).
</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

Được cài dưới dạng subagent của Gemini CLI.
Với bản clone mới, hãy tạo các file agent cho Gemini trước khi chạy trình cài đặt.

```bash
./scripts/convert.sh --tool gemini-cli
./scripts/install.sh --tool gemini-cli
```

Xem chi tiết tại [integrations/gemini-cli/README.md](integrations/gemini-cli/README.md).
</details>

<details>
<summary><strong>OpenCode</strong></summary>

Agent được đặt trong `.opencode/agents/` ở thư mục gốc của dự án (phạm vi dự án).

```bash
cd /your/project
/path/to/agency-agents/scripts/install.sh --tool opencode
```

Hoặc cài toàn cục:
```bash
mkdir -p ~/.config/opencode/agents
cp integrations/opencode/agents/*.md ~/.config/opencode/agents/
```

Kích hoạt trong OpenCode:
```
@backend-architect thiết kế API này.
```

Xem chi tiết tại [integrations/opencode/README.md](integrations/opencode/README.md).
</details>

<details>
<summary><strong>Cursor</strong></summary>

Mỗi agent trở thành một file quy tắc `.mdc` trong `.cursor/rules/` của dự án.

```bash
cd /your/project
/path/to/agency-agents/scripts/install.sh --tool cursor
```

Quy tắc được tự động áp dụng khi Cursor phát hiện chúng trong dự án. Gọi chúng một cách tường minh:
```
Dùng các quy tắc @security-engineer để review đoạn code này.
```

Xem chi tiết tại [integrations/cursor/README.md](integrations/cursor/README.md).
</details>

<details>
<summary><strong>Aider</strong></summary>

`CONVENTIONS.md` là mục lục danh sách agent: tên, mô tả của từng agent và
đường dẫn đến chỉ dẫn đầy đủ của nó. Aider giữ file quy ước trong ngữ cảnh suốt
cả phiên, mà toàn bộ nội dung các agent cộng lại khoảng một triệu token, nên file
này chỉ liệt kê agent thay vì chèn nguyên văn.

```bash
cd /your/project
/path/to/agency-agents/scripts/install.sh --tool aider
```

Sau đó gọi agent trong phiên Aider của bạn:
```
Dùng agent Frontend Developer để refactor component này.
```

Khi muốn dùng chỉ dẫn đầy đủ của một agent, hãy nạp file của nó:
```
/read-only /path/to/agency-agents/engineering/engineering-frontend-developer.md
```

Xem chi tiết tại [integrations/aider/README.md](integrations/aider/README.md).
</details>

<details>
<summary><strong>Windsurf</strong></summary>

Tất cả agent được biên dịch vào `.windsurfrules` ở thư mục gốc của dự án.

```bash
cd /your/project
/path/to/agency-agents/scripts/install.sh --tool windsurf
```

Gọi agent trong Cascade của Windsurf:
```
Dùng agent Reality Checker để xác minh phần này đã sẵn sàng cho production.
```

Xem chi tiết tại [integrations/windsurf/README.md](integrations/windsurf/README.md).
</details>

<details>
<summary><strong>OpenClaw</strong></summary>

Mỗi agent trở thành một workspace gồm `SOUL.md`, `AGENTS.md` và `IDENTITY.md` trong `~/.openclaw/agency-agents/`.

```bash
./scripts/convert.sh --tool openclaw
./scripts/install.sh --tool openclaw
```

Nếu có sẵn CLI `openclaw`, trình cài đặt sẽ tự động đăng ký từng workspace.
Hãy chạy `openclaw gateway restart` sau khi cài để kích hoạt các agent mới.

Xem chi tiết tại [integrations/openclaw/README.md](integrations/openclaw/README.md).

</details>

<details>
<summary><strong>Qwen Code</strong></summary>

SubAgent được cài vào `.qwen/agents/` ở thư mục gốc của dự án (phạm vi dự án).

> Yêu cầu Qwen Code 0.25.1 trở lên. Các bản cũ hơn không khởi chạy được agent có ví dụ code chứa placeholder `${…}` ([#1081](https://github.com/msitarzewski/agency-agents/issues/1081)).

```bash
# Chuyển đổi và cài đặt (chạy từ thư mục gốc của dự án)
cd /your/project
./scripts/convert.sh --tool qwen
./scripts/install.sh --tool qwen
```

**Cách dùng trong Qwen Code:**
- Gọi theo tên: `Dùng agent frontend-developer để review component này`
- Hoặc để Qwen tự phân công dựa trên ngữ cảnh tác vụ
- Quản lý bằng lệnh `/agents` trong chế độ tương tác

> 📚 [Tài liệu SubAgents của Qwen](https://qwenlm.github.io/qwen-code-docs/en/users/features/sub-agents/)

</details>

<details>
<summary><strong>Kimi Code</strong></summary>

Agent được chuyển sang định dạng Kimi Code CLI (YAML + system prompt) và cài vào `~/.config/kimi/agents/`.

```bash
# Chuyển đổi và cài đặt
./scripts/convert.sh --tool kimi
./scripts/install.sh --tool kimi
```

**Cách dùng với Kimi Code:**
```bash
# Dùng một agent
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml

# Trong một dự án
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml \
     --work-dir /your/project \
     "Review component React này"
```

Xem chi tiết tại [integrations/kimi/README.md](integrations/kimi/README.md).

</details>

<details>
<summary><strong>Codex</strong></summary>

Mỗi agent được chuyển thành file TOML agent tùy chỉnh của Codex và cài vào `~/.codex/agents/`.

```bash
./scripts/convert.sh --tool codex
./scripts/install.sh --tool codex
```

Sau đó gọi agent tùy chỉnh theo tên trong Codex:
```
Dùng agent Frontend Developer để review component này.
```

Xem chi tiết tại [integrations/codex/README.md](integrations/codex/README.md).
</details>

<details>
<summary><strong>DeepSeek Harness</strong></summary>

Mỗi agent trở thành một skill DSH (`SKILL.md` với frontmatter Agent-Skills) trong `${DSH_HOME:-$HOME/.dsh}/skills/agency-<slug>/`. Skill được phát hiện trực tiếp, không cần khởi động lại.

```bash
./scripts/convert.sh --tool dsh
./scripts/install.sh --tool dsh
```

Thư mục home tùy chỉnh:
```bash
DSH_HOME=~/.config/dsh ./scripts/install.sh --tool dsh
```

Cài theo phạm vi dự án (chạy từ thư mục gốc của dự án):
```bash
DSH_SKILLS_DIR=.dsh/skills ./scripts/install.sh --tool dsh
```

Kích hoạt trong DeepSeek Harness, mặc định cả người dùng lẫn mô hình đều gọi được:
```
/agency-frontend-developer review component React này
```

Xem chi tiết tại [integrations/dsh/README.md](integrations/dsh/README.md).
</details>

<details>
<summary><strong>Trae</strong></summary>

Mỗi agent trở thành một skill Trae (`SKILL.md` với frontmatter Agent-Skills) trong `~/.trae/skills/agency-<slug>/` (Trae CN: `~/.trae-cn/skills/`).

```bash
./scripts/convert.sh --tool trae
./scripts/install.sh --tool trae
```

Cài theo phạm vi dự án: chạy lệnh này từ thư mục gốc của dự án, dùng đường dẫn đầy đủ đến bản sao repo này của bạn. Trae chỉ nạp skill dự án từ những thư mục bạn tin cậy.
```bash
TRAE_SKILLS_DIR=.trae/skills /path/to/agency-agents/scripts/install.sh --tool trae
```

Xem chi tiết tại [integrations/trae/README.md](integrations/trae/README.md).
</details>

<details>
<summary><strong>MiniMax Code</strong></summary>

Mỗi agent trở thành một skill MiniMax Code (`SKILL.md` với frontmatter Agent-Skills) trong `${MINIMAX_DATA_DIR:-$HOME/.minimax}/skills/agency-<slug>/`.

```bash
./scripts/convert.sh --tool mcode
./scripts/install.sh --tool mcode
```

Cài theo phạm vi dự án: chạy lệnh này từ thư mục gốc của dự án, dùng đường dẫn đầy đủ đến bản sao repo này của bạn.
```bash
/path/to/agency-agents/scripts/install.sh --tool mcode --path .minimax/skills
```

Dùng agent bằng cách gõ `/` kèm tên của nó:
```
/agency-frontend-developer review component React này
```

Xem [integrations/mcode/README.md](integrations/mcode/README.md) để biết cách cài ít agent hơn, dùng thư mục dữ liệu tùy chỉnh và các chi tiết khác.
</details>

---

### Tạo lại sau khi thay đổi

Khi bạn thêm agent mới hoặc sửa agent hiện có, hãy tạo lại toàn bộ file tích hợp:

```bash
./scripts/convert.sh                    # tạo lại tất cả (tuần tự)
./scripts/convert.sh --parallel         # tạo lại tất cả song song (nhanh hơn)
./scripts/convert.sh --tool codex       # chỉ tạo lại một công cụ
./scripts/convert.sh --tool cursor      # chỉ tạo lại một công cụ
```

---

## 🗺️ Lộ trình

- [ ] Công cụ web tương tác để chọn agent
- [x] Ví dụ quy trình đa agent -- xem [examples/](examples/)
- [x] Script tích hợp đa công cụ (Claude Code, GitHub Copilot, Antigravity, Gemini CLI, OpenCode, OpenClaw, Cursor, Aider, Windsurf, Qwen Code, Kimi Code, Codex, Osaurus, Hermes)
- [ ] Video hướng dẫn thiết kế agent
- [ ] Chợ agent của cộng đồng
- [ ] "Trắc nghiệm tính cách" agent để ghép với dự án
- [ ] Chuỗi bài giới thiệu "Agent của tuần"

---

## 🌐 Bản dịch và bản địa hóa của cộng đồng

Các bản dịch và bản điều chỉnh theo khu vực do cộng đồng duy trì. Chúng được duy trì độc lập -- xem từng repo để biết phạm vi và khả năng tương thích phiên bản.

| Ngôn ngữ | Người duy trì | Liên kết | Ghi chú |
|----------|-----------|------|-------|
| 🇨🇳 简体中文 (zh-CN) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh) | 141 agent đã dịch + 46 agent gốc cho thị trường Trung Quốc |
| 🇨🇳 简体中文 (zh-CN) | [@dsclca12](https://github.com/dsclca12) | [agent-teams](https://github.com/dsclca12/agent-teams) | Bản dịch độc lập, có bản địa hóa cho Bilibili, WeChat, Xiaohongshu |
| 🇧🇷 Português brasileiro (pt-BR) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-pt-BR](https://github.com/jnMetaCode/agency-agents-pt-BR) | Đã dịch 184 agent từ upstream; hoan nghênh PR cho thị trường Brazil |
| 🇷🇺 Русский (ru) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-ru](https://github.com/jnMetaCode/agency-agents-ru) | Đã dịch 184 agent từ upstream; hoan nghênh PR cho thị trường Nga |
| 🇮🇩 Bahasa Indonesia (id) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-id](https://github.com/jnMetaCode/agency-agents-id) | Đã dịch 184 agent từ upstream; hoan nghênh PR cho thị trường Indonesia |
| 🇸🇦 العربية (ar) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-ar](https://github.com/jnMetaCode/agency-agents-ar) | Đã dịch 184 agent từ upstream; hoan nghênh PR cho thị trường Ả Rập |
| 🇰🇷 한국어 (ko) | [@jnMetaCode](https://github.com/jnMetaCode) | [agency-agents-ko](https://github.com/jnMetaCode/agency-agents-ko) | Đã dịch đầy đủ 184 agent từ upstream; hoan nghênh PR dành riêng cho Hàn Quốc |
| 🇯🇵 日本語 (ja-JP) | [@sscodeai](https://github.com/sscodeai) | [agency-agents-ja](https://github.com/sscodeai/agency-agents-ja) | 281 agent bản địa hóa cho Nhật Bản + 97 agent gốc cho thị trường Nhật Bản + 27 quy trình |
| 🇻🇳 Tiếng Việt (vi-VN) | [@rodonguyen](https://github.com/rodonguyen) | [agency-agents](https://github.com/rodonguyen/agency-agents) | README tiếng Việt, hướng dẫn cài đặt và đóng góp, ví dụ quy trình và tóm tắt cho hơn 100 agent. Hoan nghênh PR. |

Bạn muốn thêm bản dịch? Hãy mở một issue và chúng tôi sẽ thêm liên kết vào đây.

---

## 📜 Giấy phép

Giấy phép MIT - Sử dụng tự do cho mục đích thương mại hoặc cá nhân. Ghi nguồn được trân trọng nhưng không bắt buộc.

---

## 🙏 Lời cảm ơn

Điều bắt đầu từ một chủ đề Reddit về chuyên môn hóa agent AI đã phát triển thành một thứ đáng kinh ngạc: **284 agent trên mọi ban**, được hỗ trợ bởi cộng đồng người đóng góp từ khắp nơi trên thế giới. Mỗi agent trong repo này tồn tại vì có người đủ tâm huyết để viết, kiểm thử và chia sẻ nó.

Gửi đến tất cả những ai đã mở PR, tạo issue, bắt đầu một Discussion, hay chỉ đơn giản là thử một agent rồi cho chúng tôi biết điều gì hiệu quả: xin cảm ơn. Các bạn là lý do The Agency ngày càng tốt hơn.

---

## 💬 Cộng đồng

- **GitHub Discussions**: [Chia sẻ câu chuyện thành công của bạn](https://github.com/msitarzewski/agency-agents/discussions)
- **Issues**: [Báo lỗi hoặc đề xuất tính năng](https://github.com/msitarzewski/agency-agents/issues)
- **Reddit**: Tham gia trò chuyện trên r/ClaudeAI
- **Twitter/X**: Chia sẻ với hashtag #TheAgency

---

## 🚀 Bắt đầu ngay

1. **Duyệt** các agent ở trên và tìm chuyên gia phù hợp với nhu cầu của bạn
2. **Sao chép** agent vào `~/.claude/agents/` để tích hợp với Claude Code
3. **Kích hoạt** agent bằng cách nhắc đến chúng trong cuộc trò chuyện với Claude
4. **Tùy chỉnh** tính cách và quy trình của agent theo nhu cầu riêng của bạn
5. **Chia sẻ** kết quả và đóng góp lại cho cộng đồng

---

<div align="center">

**🎭 The Agency: Đội hình AI trong mơ đang chờ bạn 🎭**

[⭐ Gắn sao cho repo](https://github.com/msitarzewski/agency-agents) • [🍴 Fork](https://github.com/msitarzewski/agency-agents/fork) • [🐛 Báo lỗi](https://github.com/msitarzewski/agency-agents/issues) • [❤️ Tài trợ](https://github.com/sponsors/msitarzewski)

Được tạo nên bằng ❤️ bởi cộng đồng, vì cộng đồng

</div>
