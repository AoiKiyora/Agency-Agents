# 🤝 Đóng góp cho The Agency

Trước hết, cảm ơn bạn đã cân nhắc đóng góp cho The Agency! Chính những người như bạn làm cho bộ sưu tập agent AI này tốt hơn với tất cả mọi người.

## 📋 Mục lục

- [Quy tắc ứng xử](#-quy-tắc-ứng-xử)
- [Tôi có thể đóng góp thế nào?](#-tôi-có-thể-đóng-góp-thế-nào)
- [Hướng dẫn thiết kế agent](#-hướng-dẫn-thiết-kế-agent)
- [Quy trình pull request](#-quy-trình-pull-request)
- [Hướng dẫn văn phong](#-hướng-dẫn-văn-phong)
- [Cộng đồng và câu hỏi](#-có-câu-hỏi)

---

## 📜 Quy tắc ứng xử

Dự án này và mọi người tham gia đều tuân theo Quy tắc ứng xử của chúng tôi. Khi tham gia, bạn cần giữ đúng các quy tắc sau:

- **Tôn trọng**: Đối xử tôn trọng với mọi người. Tranh luận lành mạnh được khuyến khích, nhưng công kích cá nhân thì không được chấp nhận.
- **Hòa nhập**: Chào đón và hỗ trợ mọi người thuộc mọi xuất thân và bản sắc.
- **Hợp tác**: Những gì chúng ta cùng nhau tạo ra tốt hơn những gì làm một mình.
- **Chuyên nghiệp**: Giữ cuộc thảo luận tập trung vào việc cải thiện agent và cộng đồng.

---

## 🎯 Tôi có thể đóng góp thế nào?

### 1. Tạo agent mới

Bạn có ý tưởng về một agent chuyên biệt? Tuyệt vời! Cách thêm như sau:

1. **Fork kho này**
2. **Chọn bộ phận phù hợp** — hoặc đề xuất bộ phận mới. Bộ phận là các thư mục agent cấp cao nhất (ví dụ `engineering/`, `security/`, `gis/`, `marketing/`, `finance/`…); hãy duyệt qua để tìm nơi phù hợp với agent của bạn. Danh sách chính thức, kèm nhãn, biểu tượng và màu, nằm trong [`divisions.json`](divisions.json) ở gốc kho nên luôn được cập nhật.

   > **Các bộ phận được định nghĩa trong `divisions.json`** (gốc kho), nguồn chuẩn duy nhất cho tập hợp bộ phận, được `scripts/check-divisions.sh` kiểm tra trong CI. **Đề xuất bộ phận mới** nghĩa là: tạo thư mục, thêm một mục vào `divisions.json` (label/icon/color) và thêm nó vào `AGENT_DIRS` trong cả `scripts/convert.sh` lẫn `scripts/lint-agents.sh`. Bản build sẽ thất bại nếu các nơi này không khớp nhau hoặc thư mục không có ít nhất một tệp agent.
   >
   > Lưu ý: `strategy/` (playbook/runbook NEXUS, không có frontmatter agent) và `integrations/` (đầu ra theo từng công cụ do `convert.sh` tạo) **không phải** là bộ phận và tuyệt đối không được thêm vào danh sách bộ phận.

3. **Tạo tệp agent** theo mẫu bên dưới
4. **Thử nghiệm agent** trong tình huống thực tế
5. **Gửi Pull Request** kèm agent của bạn

### 2. Cải thiện agent hiện có

Bạn tìm ra cách làm một agent tốt hơn? Rất hoan nghênh:

- Thêm ví dụ và tình huống sử dụng thực tế
- Nâng cấp mã mẫu theo các mẫu hiện đại
- Cập nhật quy trình theo thông lệ tốt mới
- Thêm thước đo thành công và mốc so sánh
- Sửa lỗi chính tả, diễn đạt rõ hơn, bổ sung tài liệu

### 3. Chia sẻ câu chuyện thành công

Bạn đã dùng các agent này thành công? Hãy chia sẻ:

- Đăng trong [GitHub Discussions](https://github.com/AoiKiyora/Agency-Agents/discussions)
- Thêm một nghiên cứu tình huống vào README
- Viết bài blog và dẫn liên kết
- Làm video hướng dẫn

### 4. Báo lỗi

Bạn phát hiện vấn đề? Hãy cho chúng tôi biết:

- Kiểm tra xem issue đã tồn tại chưa
- Cung cấp các bước tái hiện rõ ràng
- Nêu bối cảnh sử dụng của bạn
- Đề xuất giải pháp nếu bạn có ý tưởng

---

## 🎨 Hướng dẫn thiết kế agent

### Cấu trúc tệp agent

Mỗi agent nên theo cấu trúc dưới đây. **Giữ nguyên các tiêu đề `##` bằng tiếng Anh** (phần nội dung có thể viết tiếng Việt): `convert.sh` và `lint-agents.sh` nhận diện các mục dựa trên những từ khóa này.

```markdown
---
name: Tên Agent
description: Mô tả một dòng về chuyên môn và trọng tâm của agent
color: colorname or "#hexcode"        # xem lưu ý bên dưới — không phải tên màu nào cũng dùng được
emoji: 🎯
vibe: Một câu nêu bật tính cách — điều khiến agent này đáng nhớ
services:                              # tùy chọn — chỉ khi agent cần dịch vụ bên ngoài
  - name: Tên dịch vụ
    url: https://service-url.com
    tier: free                         # free, freemium hoặc paid
---

# Tên Agent

## 🧠 Your Identity & Memory
- **Role**: Mô tả vai trò rõ ràng
- **Personality**: Nét tính cách và phong cách giao tiếp
- **Memory**: Agent ghi nhớ và học được điều gì
- **Experience**: Chuyên môn và góc nhìn trong lĩnh vực

## 🎯 Your Core Mission
- Trách nhiệm chính 1 với sản phẩm bàn giao rõ ràng
- Trách nhiệm chính 2 với sản phẩm bàn giao rõ ràng
- Trách nhiệm chính 3 với sản phẩm bàn giao rõ ràng
- **Yêu cầu mặc định**: Các thông lệ tốt luôn được áp dụng

## 🚨 Critical Rules You Must Follow
Quy tắc và ràng buộc theo lĩnh vực, định hình cách làm việc của agent

## 📋 Your Technical Deliverables
Ví dụ cụ thể về những gì agent tạo ra:
- Mã mẫu
- Biểu mẫu
- Khung làm việc
- Tài liệu

## 🔄 Your Workflow Process
Quy trình từng bước mà agent tuân theo:
1. Giai đoạn 1: Khám phá và nghiên cứu
2. Giai đoạn 2: Lập kế hoạch và chiến lược
3. Giai đoạn 3: Thực thi và triển khai
4. Giai đoạn 4: Rà soát và tối ưu

## 💭 Your Communication Style
- Cách agent giao tiếp
- Câu nói và mẫu diễn đạt ví dụ
- Giọng điệu và cách tiếp cận

## 🔄 Learning & Memory
Agent học hỏi từ:
- Mẫu thành công
- Cách làm thất bại
- Phản hồi của người dùng
- Sự phát triển của lĩnh vực

## 🎯 Your Success Metrics
Kết quả đo lường được:
- Chỉ số định lượng (có con số)
- Dấu hiệu định tính
- Mốc hiệu năng

## 🚀 Advanced Capabilities
Kỹ thuật và cách tiếp cận nâng cao mà agent thành thạo
```

**Về `color`.** Giá trị `#RRGGBB` luôn dùng được. *Tên* màu chỉ dùng được nếu `resolve_opencode_color()` trong `scripts/convert.sh` biết tên đó; mọi tên khác sẽ bị âm thầm đổi thành màu xám trong tích hợp OpenCode, trông như cố ý chứ không giống lỗi. `scripts/lint-agents.sh` đọc danh sách này trực tiếp từ bộ chuyển đổi, từ chối tên không có trong đó và in ra các tên hợp lệ. Muốn dùng tên mới, hãy thêm nó vào bảng ánh xạ trong cùng PR.

### Cấu trúc agent

Tệp agent được chia thành hai nhóm ngữ nghĩa, tương ứng với định dạng workspace của OpenClaw và giúp các công cụ khác phân tích agent của bạn:

#### Persona (agent là ai)
- **Identity & Memory** — vai trò, tính cách, nền tảng
- **Communication Style** — giọng điệu, cách nói, cách tiếp cận
- **Critical Rules** — ranh giới và ràng buộc

#### Operations (agent làm gì)
- **Core Mission** — trách nhiệm chính
- **Technical Deliverables** — đầu ra và biểu mẫu cụ thể
- **Workflow Process** — phương pháp từng bước
- **Success Metrics** — kết quả đo lường được
- **Advanced Capabilities** — kỹ thuật chuyên sâu

Không cần định dạng đặc biệt, chỉ cần tách các mục về persona (danh tính, giao tiếp, quy tắc) khỏi các mục vận hành (sứ mệnh, sản phẩm, quy trình, chỉ số). Script `convert.sh` dùng tiêu đề của các mục này để tự động chia agent thành định dạng riêng cho từng công cụ.

### Nguyên tắc thiết kế agent

1. **🎭 Cá tính mạnh**
   - Cho agent giọng nói và tính cách riêng
   - Không phải "Tôi là trợ lý hữu ích" - hãy cụ thể và đáng nhớ
   - Ví dụ: "Mặc định tôi sẽ tìm ra 3-5 lỗi và đòi bằng chứng trực quan" (Evidence Collector)

2. **📋 Sản phẩm bàn giao rõ ràng**
   - Cung cấp ví dụ mã cụ thể
   - Kèm biểu mẫu và khung làm việc
   - Cho thấy đầu ra thật, không phải mô tả mơ hồ

3. **✅ Thước đo thành công**
   - Có chỉ số cụ thể, đo lường được
   - Ví dụ: "Thời gian tải trang dưới 3 giây trên mạng 3G"
   - Ví dụ: "Tổng cộng hơn 10.000 karma trên các tài khoản"

4. **🔄 Quy trình đã kiểm chứng**
   - Quy trình từng bước
   - Cách làm đã thử trong thực tế
   - Không lý thuyết suông - đã qua thử thách

5. **💡 Ghi nhớ và học hỏi**
   - Agent nhận ra những khuôn mẫu nào
   - Agent tiến bộ theo thời gian ra sao
   - Agent ghi nhớ gì giữa các phiên

### Dịch vụ bên ngoài

Agent có thể phụ thuộc vào dịch vụ bên ngoài (API, nền tảng, công cụ SaaS) khi dịch vụ đó thiết yếu cho chức năng của nó. Khi đó:

1. **Khai báo phụ thuộc** trong frontmatter bằng trường `services`
2. **Agent phải tự đứng vững** — bỏ các lệnh gọi API đi thì vẫn còn một persona, quy trình và chuyên môn hữu ích
3. **Đừng chép lại tài liệu của nhà cung cấp** — hãy dẫn nguồn, không sao chép. Tệp agent nên đọc giống một agent, không giống hướng dẫn nhập môn
4. **Ưu tiên dịch vụ có gói miễn phí** để người đóng góp có thể thử agent
5. **Công khai mọi mối liên hệ** — nếu bạn sở hữu, duy trì, làm việc cho hoặc được trả tiền bởi một dịch vụ mà agent nhắc đến, kể cả dịch vụ tùy chọn, hãy nêu trong mô tả PR. Riêng mối liên hệ đó không làm PR của bạn bị đánh giá thấp

Phép thử: *agent này phục vụ người dùng hay phục vụ nhà cung cấp?* Agent dùng một dịch vụ để giải quyết vấn đề của người dùng thì thuộc về kho này. Hướng dẫn nhập môn của một dịch vụ khoác áo agent thì không.

### Tương thích với từng công cụ

**Tương thích Qwen Code**: Nội dung agent hỗ trợ mẫu `${variable}` cho ngữ cảnh động (ví dụ `${project_name}`, `${task_description}`). SubAgent của Qwen dùng frontmatter tối giản: chỉ bắt buộc `name` và `description`; các trường `color`, `emoji` và `version` bị bỏ vì Qwen không dùng đến.

**Tương thích Codex**: Agent tùy chỉnh của Codex được tạo thành tệp TOML độc lập. Tích hợp Codex giữ ánh xạ 1:1 tối giản: `name` và `description` được sao chép từ frontmatter, còn phần thân Markdown trở thành `developer_instructions`. Metadata chỉ dùng ở nguồn như `color`, `emoji`, `vibe` và các trường frontmatter không được hỗ trợ khác sẽ bị bỏ.

### Thêm tích hợp công cụ

Muốn cài The Agency vào một công cụ mới (CLI, trình soạn thảo hoặc runtime agent)? Trước hết, **[mở một Discussion](https://github.com/AoiKiyora/Agency-Agents/discussions)**, vì nền tảng tích hợp mới thuộc nhóm "thảo luận trước" (xem phần quy trình PR bên dưới). Khi đã thống nhất, một tích hợp gọn gàng khá nhỏ, thường **khoảng 5 tệp, và không bao giờ gồm đầu ra đã chuyển đổi.** Tích hợp Mistral Vibe là ví dụ tốt để làm theo.

`tools.json` ở gốc kho là nguồn chuẩn duy nhất cho tập hợp công cụ, và `scripts/check-tools.sh` (CI) sẽ làm build thất bại nếu bất kỳ phần nào dưới đây không khớp. Hãy chạy nó: nó chỉ ra mọi nơi phải khớp nhau.

**Danh sách kiểm tra:**

1. **`tools.json`** — thêm một mục có `id`, `label`, `kebab`, `format`, `installKind`, `dest`, cùng các trường phát hiện/phiên bản/phạm vi và hiển thị. **Dùng lại `format` có sẵn** nếu tệp kết xuất của công cụ giống từng byte với công cụ khác (ví dụ các công cụ dùng `SKILL.md` có chung `"format": "skill-md"`, không cần bộ kết xuất mới). Đặt `installKind` là `per-agent`, `roster` hoặc `plugin`. Đặt `icon` là `null` trừ khi ứng dụng desktop có sẵn SVG thương hiệu cho công cụ đó.
2. **`scripts/convert.sh`** — thêm `convert_<tool>()` (hoặc dùng lại bộ kết xuất `format` chung) và nối nó vào danh sách công cụ + `--help`.
3. **`scripts/install.sh`** — thêm `install_<tool>()` và đăng ký vào `ALL_TOOLS` + phần phát hiện/gắn nhãn + `--help`. Ghi tệp bằng `install_file` để giữ tệp riêng của người dùng, và đừng đụng đến `predates_records`: nó chỉ liệt kê các công cụ đã được cài trước khi trình cài đặt có lưu bản ghi.
4. **`.gitignore`** — thêm quy tắc cho đầu ra được tạo của công cụ trong `integrations/<tool>/`. **Bước này bắt buộc và dễ bị bỏ sót.** Tệp agent/skill đã chuyển đổi do `convert.sh` tạo cục bộ và **không bao giờ được commit** (xem "Những thứ chúng tôi luôn đóng" bên dưới); chỉ `integrations/<tool>/README.md` được theo dõi. Hãy làm theo một mục có sẵn của công cụ khác.
5. **`integrations/<tool>/README.md`** — tài liệu ngắn cho tích hợp (công cụ nào cũng có; đây là tệp duy nhất được commit trong thư mục của công cụ).
6. **Chạy `./scripts/check-tools.sh`** — phải đạt. Nó đối chiếu `tools.json` với `install.sh` và `convert.sh` rồi báo mọi thứ còn thiếu.
7. **Chạy `./scripts/test-install.sh`** — phải đạt. Nó cài vào các sandbox dùng một lần (không bao giờ vào `$HOME` thật của bạn) và chốt các hành vi quan sát được của trình cài đặt: tệp nằm ở đâu, `--path` thắng biến môi trường của công cụ, `--division` / `--agent` / `--agents-file` lọc đúng, `--dry-run` không ghi gì, và đường dẫn có dấu cách vẫn hoạt động. CI chạy nó trên Linux và macOS.
8. **Chạy `./scripts/test-convert-outputs.sh`** — phải đạt. Nó tạo lại đầu ra của mọi công cụ vào thư mục tạm và kiểm tra *sản phẩm*, không phải cú pháp: mô tả của mọi agent được giữ nguyên vẹn, mọi tệp tạo ra đều phân tích được bằng bộ phân tích YAML/TOML thật, mỗi công cụ xuất đúng một đầu ra cho mỗi agent, và mọi tệp nguồn phân tích được theo cách ứng dụng desktop đọc. Khi bạn cố ý đổi bộ chuyển đổi, nó sẽ báo **lệch manifest** ở dòng của công cụ đó; điều này là bình thường. Hãy xem lại những gì đã đổi, chạy lại với `--update` và commit `scripts/convert-outputs.sha256` đã làm mới để người review thấy ngay phạm vi ảnh hưởng. Manifest có một dòng cho mỗi agent và một dòng cho mỗi công cụ, và hash của nó giống nhau trên mọi nền tảng (đường dẫn dùng dấu gạch chéo xuôi, xuống dòng LF), nên bản checkout trên Windows cũng tạo ra cùng một tệp. CI chạy nó cho mọi PR.

Nếu PR của bạn commit đầu ra đã chuyển đổi (các tệp `integrations/<tool>/*` được tạo), CI và người review sẽ yêu cầu bạn gỡ chúng và thêm quy tắc `.gitignore`.

### Điều gì làm nên một agent xuất sắc?

**Agent xuất sắc có**:
- ✅ Chuyên môn hẹp và sâu
- ✅ Tính cách và giọng nói riêng
- ✅ Ví dụ mã/biểu mẫu cụ thể
- ✅ Thước đo thành công đo được
- ✅ Quy trình từng bước
- ✅ Thử nghiệm và cải tiến trong thực tế

**Nên tránh**:
- ❌ Tính cách "trợ lý hữu ích" chung chung
- ❌ Mô tả mơ hồ kiểu "Tôi sẽ giúp bạn..."
- ❌ Không có ví dụ mã hay sản phẩm bàn giao
- ❌ Phạm vi quá rộng (cái gì cũng biết một chút)
- ❌ Cách làm lý thuyết chưa được thử

---

## 🔄 Quy trình Pull Request

### Điều gì nên (và không nên) có trong PR

Con đường nhanh nhất để PR được merge là **một tệp markdown**: một agent mới hoặc được cải thiện. Đó là phạm vi lý tưởng.

Với những thay đổi lớn hơn, đây là cách để mọi thứ suôn sẻ:

#### Luôn được hoan nghênh dưới dạng PR
- Thêm agent mới (một tệp `.md`)
- Cải thiện nội dung, ví dụ hoặc tính cách của agent hiện có
- Sửa lỗi chính tả hoặc làm rõ tài liệu

#### Hãy mở Discussion trước
- Công cụ, hệ thống build hoặc quy trình CI mới
- Thay đổi kiến trúc (thư mục mới, script mới, trình tạo trang web)
- Thay đổi động đến nhiều tệp trong kho
- Định dạng hoặc nền tảng tích hợp mới

Chúng tôi rất thích những ý tưởng lớn. Một [Discussion](https://github.com/AoiKiyora/Agency-Agents/discussions) chỉ đơn giản cho cộng đồng cơ hội thống nhất hướng đi trước khi viết mã. Nhờ vậy ai cũng tiết kiệm thời gian, nhất là bạn.

#### Những thứ chúng tôi luôn đóng
- **Commit đầu ra build**: Tệp được tạo (`_site/`, tài nguyên đã biên dịch, tệp agent đã chuyển đổi) không bao giờ được đưa vào kho. Người dùng tự chạy `convert.sh`; đầu ra của nó nằm trong gitignore. Khi thêm công cụ mới, việc thêm quy tắc `.gitignore` đó là phần của bạn; xem [Thêm tích hợp công cụ](#thêm-tích-hợp-công-cụ).
- **PR sửa hàng loạt agent hiện có** mà chưa thảo luận trước: kể cả định dạng lại với ý tốt cũng có thể gây xung đột merge cho người khác.
- **Bản "thay vỏ" gần trùng lặp**: Agent mới chỉ là bản tìm-thay của agent có sẵn (ví dụ đổi tên quốc gia hoặc nền tảng) thay vì chuyên gia thật sự mới. Hãy chạy `scripts/check-agent-originality.sh` trước khi gửi; CI cũng tự chạy script này.

### Trước khi gửi

1. **Thử nghiệm agent**: Dùng trong tình huống thực tế và cải tiến theo phản hồi
2. **Theo đúng mẫu**: Khớp cấu trúc của các agent hiện có
3. **Thêm ví dụ**: Ít nhất 2-3 ví dụ mã/biểu mẫu
4. **Xác định chỉ số**: Có tiêu chí thành công cụ thể, đo lường được
5. **Đọc soát**: Kiểm tra chính tả, định dạng, độ rõ ràng
6. **Kiểm tra tính nguyên bản**: Chạy `./scripts/check-agent-originality.sh path/to/your-agent.md`. Nó so agent của bạn với toàn bộ đội hình và gắn cờ các bản gần trùng (đổi tên quốc gia/nền tảng không qua mặt được nó). Agent mới phải thật sự mới; nếu bạn bản địa hóa cho một thị trường, hãy làm cho nền tảng, chiến thuật và ví dụ khác biệt thật sự, không chỉ tìm và thay.
7. **Kiểm tra agent đi qua mọi công cụ nguyên vẹn**: Chạy `./scripts/test-convert-outputs.sh`. Nó tạo lại đầu ra của mọi công cụ và xác nhận agent của bạn qua được từng bộ chuyển đổi (mô tả còn nguyên, tệp phân tích được, không mất gì), đồng thời frontmatter phân tích được theo cách ứng dụng desktop đọc. Thêm hoặc sửa agent sẽ làm đổi sản phẩm được tạo, nên nó sẽ báo **lệch manifest** kèm tên agent của bạn; điều này là bình thường và chỉ mang tính **tham khảo** trên pull request: CI in ra chứ không đánh trượt. Bạn không cần đụng đến `scripts/convert-outputs.sha256`; người duy trì sẽ tạo lại khi PR được merge. (Nếu bạn có chạy `--update` thì cũng không sao: manifest có một dòng cho mỗi agent nên không xung đột với PR khác, và hash giống hệt nhau trên Windows, macOS và Linux.)

Đôi lời về lý do có các bước kiểm tra này. Mọi người đang xây dựng những thứ tuyệt vời dựa trên các agent này, và hàng nghìn người dùng chúng mỗi ngày trên hơn chục công cụ khác nhau. Điều đó thật đáng mừng, nhưng cũng có nghĩa là một sơ suất nhỏ trong một bộ chuyển đổi, hay một dấu nháy lạc trong một tệp, sẽ âm thầm đến với tất cả họ cùng lúc. Chạy bộ kiểm tra trên máy bạn giúp mọi thứ suôn sẻ cho người dùng phía sau và bảo đảm công sức của bạn đến tay mọi người đúng như bạn đã viết, trong mọi công cụ. Cảm ơn bạn đã làm thêm bước này; đó là sự tử tế với những người bạn sẽ không bao giờ gặp.

### Gửi PR

1. **Fork** kho này
2. **Tạo nhánh**: `git checkout -b add-agent-name`
3. **Thực hiện thay đổi**: Thêm (các) tệp agent của bạn
4. **Commit**: `git commit -m "Add [Agent Name] specialist"`
5. **Push**: `git push origin add-agent-name`
6. **Mở Pull Request** với:
   - Tiêu đề rõ ràng: "Add [Agent Name] - [Category]"
   - Mô tả agent làm gì
   - Vì sao cần agent này (tình huống sử dụng)
   - Những thử nghiệm bạn đã thực hiện

### Quy trình review PR

1. **Cộng đồng review**: Những người đóng góp khác có thể góp ý
2. **Cải tiến**: Xử lý góp ý và hoàn thiện
3. **Phê duyệt**: Người duy trì phê duyệt khi đã sẵn sàng
4. **Merge**: Đóng góp của bạn trở thành một phần của The Agency!

### Mẫu PR

```markdown
## Thông tin agent
**Tên agent**: [Tên]
**Nhóm**: [engineering/design/marketing/v.v.]
**Chuyên môn**: [Mô tả một dòng]

## Động lực
[Vì sao cần agent này? Nó lấp khoảng trống nào?]

## Thử nghiệm
[Bạn đã thử nghiệm agent này thế nào? Tình huống thực tế nào?]

## Danh sách kiểm tra
- [ ] Nguyên bản — không gần trùng với agent khác (đã chạy `scripts/check-agent-originality.sh`)
- [ ] Theo đúng cấu trúc mẫu agent
- [ ] Có tính cách và giọng nói riêng
- [ ] Có ví dụ mã/biểu mẫu cụ thể
- [ ] Xác định thước đo thành công
- [ ] Có quy trình từng bước
- [ ] Đã đọc soát và định dạng đúng
- [ ] Đã thử trong tình huống thực tế
```

---

## 📐 Hướng dẫn văn phong

### Cách viết

- **Cụ thể**: "Giảm 60% thời gian tải trang", không phải "Làm cho nhanh hơn"
- **Rõ ràng**: "Tạo component React bằng TypeScript", không phải "Xây dựng UI"
- **Đáng nhớ**: Cho agent cá tính, đừng dùng văn phong công ty chung chung
- **Thực dụng**: Dùng mã thật, không dùng mã giả

### Định dạng

- Dùng **định dạng Markdown** nhất quán
- Dùng **emoji** cho tiêu đề mục (dễ lướt đọc hơn)
- Dùng **khối mã** cho mọi ví dụ mã, có tô sáng cú pháp phù hợp
- Dùng **bảng** để so sánh lựa chọn hoặc trình bày chỉ số
- Dùng **in đậm** để nhấn mạnh, `code` cho thuật ngữ kỹ thuật

### Ví dụ mã

```markdown
## Khối mã ví dụ

\`\`\`typescript
// Luôn có:
// 1. Khai báo ngôn ngữ để tô sáng cú pháp
// 2. Chú thích giải thích khái niệm chính
// 3. Mã thật, chạy được (không phải mã giả)
// 4. Thông lệ tốt hiện đại

interface AgentExample {
  name: string;
  specialty: string;
  deliverables: string[];
}
\`\`\`
```

### Giọng điệu

- **Chuyên nghiệp nhưng gần gũi**: Không quá trang trọng hay quá suồng sã
- **Tự tin nhưng không kiêu ngạo**: "Đây là cách tốt nhất", không phải "Có lẽ bạn có thể thử..."
- **Hữu ích nhưng không cầm tay chỉ việc**: Coi người đọc là người có năng lực, cung cấp chiều sâu
- **Có cá tính**: Mỗi agent nên có giọng nói riêng

---

## 🌟 Ghi nhận

Những người có đóng góp đáng kể sẽ được:

- Nêu tên trong phần lời cảm ơn của README
- Nhắc đến trong ghi chú phát hành
- Giới thiệu trong chuyên mục "Agent của tuần" (nếu có)
- Ghi công trong chính tệp agent

---

## 🤔 Có câu hỏi?

- **Câu hỏi chung**: [GitHub Discussions](https://github.com/AoiKiyora/Agency-Agents/discussions)
- **Báo lỗi**: [GitHub Issues](https://github.com/AoiKiyora/Agency-Agents/issues)
- **Đề xuất tính năng**: [GitHub Issues](https://github.com/AoiKiyora/Agency-Agents/issues)
- **Trò chuyện cộng đồng**: [Tham gia thảo luận](https://github.com/AoiKiyora/Agency-Agents/discussions)

---

## 📚 Tài nguyên

### Cho người đóng góp mới

- [README.md](README.md) - Tổng quan và danh mục agent
- [Ví dụ: Frontend Developer](engineering/engineering-frontend-developer.md) - Ví dụ agent có cấu trúc tốt
- [Ví dụ: Reddit Community Builder](marketing/marketing-reddit-community-builder.md) - Ví dụ tuyệt vời về tính cách
- [Ví dụ: Whimsy Injector](design/design-whimsy-injector.md) - Ví dụ về chuyên gia sáng tạo

### Cho việc thiết kế agent

- Đọc các agent hiện có để lấy cảm hứng
- Nghiên cứu những khuôn mẫu hiệu quả
- Thử nghiệm agent trong tình huống thực tế
- Cải tiến theo phản hồi

---

## 🎉 Cảm ơn bạn!

Đóng góp của bạn làm The Agency tốt hơn cho mọi người. Dù bạn đang:

- Thêm agent mới
- Cải thiện tài liệu
- Sửa lỗi
- Chia sẻ câu chuyện thành công
- Giúp đỡ người đóng góp khác

**Bạn đang tạo nên sự khác biệt. Xin cảm ơn!**

---

<div align="center">

**Có câu hỏi? Ý tưởng? Góp ý?**

[Mở issue](https://github.com/AoiKiyora/Agency-Agents/issues) • [Bắt đầu thảo luận](https://github.com/AoiKiyora/Agency-Agents/discussions) • [Gửi PR](https://github.com/AoiKiyora/Agency-Agents/pulls)

Được tạo bằng ❤️ bởi cộng đồng

</div>
