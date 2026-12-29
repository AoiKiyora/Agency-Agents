# Tích hợp OpenCode

> **❌ Đừng làm thế này:**
>
> ```bash
> # SAI — sẽ thất bại với lỗi kiểm tra schema
> cp Agency-Agents/engineering/*.md .opencode/agents/
> ```
>
> **✅ Hãy làm thế này:**
>
> ```bash
> /path/to/Agency-Agents/scripts/install.sh --tool opencode
> ```
>
> Tệp nguồn dùng tên màu và trường `tools` mà OpenCode từ chối. Trình cài đặt tự động chuyển chúng sang mã hex `#RRGGBB` và loại bỏ các trường không tương thích.

Agent OpenCode là các tệp `.md` có frontmatter YAML, lưu trong `.opencode/agents/`. Bộ chuyển đổi ánh xạ tên màu sang mã hex và thêm `mode: subagent` để agent được gọi khi cần qua `@agent-name` thay vì làm rối bộ chọn agent chính.

## Cài đặt

```bash
# Chạy từ thư mục gốc dự án
cd /your/project
/path/to/Agency-Agents/scripts/install.sh --tool opencode
```

Lệnh này tạo các tệp `.opencode/agents/<slug>.md` trong thư mục dự án.

## Kích hoạt agent

Trong OpenCode, gọi subagent bằng tiền tố `@`:

```
@frontend-developer hãy giúp xây dựng component này.
```

```
@reality-checker hãy review PR này.
```

Bạn cũng có thể chọn agent từ bộ chọn agent trong giao diện OpenCode.

## Định dạng agent

Mỗi tệp agent được tạo chứa:

```yaml
---
name: Frontend Developer
description: Expert frontend developer specializing in modern web technologies...
mode: subagent
color: "#00FFFF"
---
```

- **mode: subagent** — agent dùng khi cần, không hiện trong danh sách chính chuyển bằng phím Tab
- **color** — mã hex (tên màu từ tệp nguồn được chuyển đổi tự động)

## Phạm vi dự án và toàn cục

Agent trong `.opencode/agents/` có **phạm vi dự án**. Để dùng chúng toàn cục cho mọi dự án, trước tiên hãy tạo tệp agent rồi cài với `--path`:

```bash
./scripts/convert.sh --tool opencode
./scripts/install.sh --tool opencode --path ~/.config/opencode/agents
```

## Tạo lại

```bash
./scripts/convert.sh --tool opencode
```
