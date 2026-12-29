# Tích hợp Codex

Chuyển tất cả agent của Agency thành tệp TOML agent tùy chỉnh của Codex. Mỗi agent nguồn trở thành một tệp `.toml` độc lập chứa các trường tối thiểu Codex yêu cầu: `name`, `description` và `developer_instructions`.

## Cài đặt

### Điều kiện cần

- Đã cài [Codex](https://developers.openai.com/codex/overview)

### Chuyển đổi và cài đặt

```bash
# Tạo tệp tích hợp (bắt buộc với bản clone mới)
./scripts/convert.sh --tool codex

# Cài agent
./scripts/install.sh --tool codex
```

Lệnh này sao chép các tệp agent đã tạo vào `~/.codex/agents/`.

## Định dạng được tạo

Mỗi tệp được tạo nằm ở:

```text
integrations/codex/agents/<slug>.toml
```

Ánh xạ được cố ý giữ tối giản:

- `name` được sao chép nguyên từ frontmatter nguồn
- `description` được sao chép nguyên từ frontmatter nguồn
- `developer_instructions` chứa toàn bộ phần thân Markdown, không thay đổi

Metadata chỉ dùng ở nguồn như `color`, `emoji`, `vibe` và các trường frontmatter không được hỗ trợ khác sẽ bị bỏ.

## Cách dùng

Sau khi cài, gọi agent tùy chỉnh theo tên trong Codex:

```text
Dùng agent Frontend Developer để review component này.
```

Codex lấy trường `name` trong tệp TOML làm chuẩn, nên slug trong tên tệp chỉ để bảo đảm an toàn cho hệ thống tệp.

## Tạo lại

Sau khi sửa agent nguồn:

```bash
./scripts/convert.sh --tool codex
./scripts/install.sh --tool codex
```

## Xử lý sự cố

### Không tìm thấy tích hợp Codex

Hãy tạo các tệp Codex trước khi cài:

```bash
./scripts/convert.sh --tool codex
```

### Không phát hiện được Codex

Bảo đảm `codex` có trong PATH, hoặc `~/.codex/` đã tồn tại:

```bash
which codex
codex --help
```
