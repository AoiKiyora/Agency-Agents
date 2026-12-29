# Tích hợp Mistral Vibe

Mistral Vibe dùng hai tệp cho mỗi agent:
- Một tệp cấu hình TOML (`~/.vibe/agents/<slug>.toml`)
- Một tệp prompt Markdown (`~/.vibe/prompts/<slug>.md`)

Các tệp được tạo từ `scripts/convert.sh --tool vibe`, lệnh này ghi cho mỗi agent một cấu hình TOML và một tệp prompt Markdown, lần lượt vào `integrations/vibe/agents/` và `integrations/vibe/prompts/`.

## Tạo tệp

Từ thư mục gốc của kho:

```bash
./scripts/convert.sh --tool vibe
```

## Cài đặt

Chạy trình cài đặt từ thư mục đích:

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool vibe
```

Lệnh này sao chép các tệp đã tạo vào:

```text
~/.vibe/agents/<slug>.toml
~/.vibe/prompts/<slug>.md
```

Bạn có thể đổi đích bằng biến môi trường `VIBE_HOME`:

```bash
VIBE_HOME=~/.config/vibe ./scripts/install.sh --tool vibe
```

## Định dạng được tạo

Mỗi cặp tệp agent được tạo nằm ở:

```text
integrations/vibe/agents/<slug>.toml
integrations/vibe/prompts/<slug>.md
```

### Tệp TOML của agent

Cấu hình agent Vibe tối thiểu:

```toml
agent_type = "agent"
system_prompt_id = "<slug>"
```

Người dùng có thể chỉ định `active_model` trong tệp TOML của agent hoặc dùng mô hình mặc định trong cấu hình Vibe.

### Tệp prompt Markdown

Tệp prompt chứa:
- Tiêu đề có tên agent
- Mô tả của agent
- Toàn bộ phần thân Markdown từ agent nguồn

## Cách dùng

Sau khi cài, gọi agent trong Mistral Vibe bằng system prompt ID của chúng (trùng với slug trong tên tệp).

Ví dụ:
```text
Dùng agent Code Reviewer để phân tích pull request này.
```

## Lọc

Chỉ cài những bộ phận hoặc agent cụ thể:

```bash
# Chỉ cài bộ phận engineering
./scripts/install.sh --tool vibe --division engineering

# Chỉ cài agent code-reviewer
./scripts/install.sh --tool vibe --agent code-reviewer
```

## Tạo lại

Sau khi sửa agent nguồn:

```bash
./scripts/convert.sh --tool vibe
./scripts/install.sh --tool vibe
```

## Xử lý sự cố

### Không phát hiện được Mistral Vibe

Bảo đảm `vibe` có trong PATH, hoặc `~/.vibe/` đã tồn tại:

```bash
which vibe
vibe --version
```

### Chưa tạo tệp tích hợp

Hãy tạo các tệp Vibe trước khi cài:

```bash
./scripts/convert.sh --tool vibe
```
