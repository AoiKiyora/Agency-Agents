# Tích hợp Kimi Code CLI

Chuyển tất cả agent của Agency thành đặc tả agent của Kimi Code CLI. Mỗi agent trở thành một thư mục chứa `agent.yaml` (đặc tả agent) và `system.md` (system prompt).

## Cài đặt

### Điều kiện cần

- Đã cài [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli)

### Các bước cài

```bash
# Tạo tệp tích hợp (bắt buộc với bản clone mới)
./scripts/convert.sh --tool kimi

# Cài agent
./scripts/install.sh --tool kimi
```

Lệnh này sao chép agent vào `~/.config/kimi/agents/`.

## Cách dùng

### Kích hoạt agent

Dùng cờ `--agent-file` để nạp một agent cụ thể:

```bash
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml
```

### Trong một dự án

```bash
cd /your/project
kimi --agent-file ~/.config/kimi/agents/frontend-developer/agent.yaml \
     --work-dir /your/project \
     "Review component React này về vấn đề hiệu năng"
```

### Liệt kê agent đã cài

```bash
ls ~/.config/kimi/agents/
```

## Cấu trúc agent

Mỗi thư mục agent chứa:

```
~/.config/kimi/agents/frontend-developer/
├── agent.yaml    # Đặc tả agent (công cụ, subagent)
└── system.md     # System prompt gồm tính cách và chỉ dẫn
```

### Định dạng agent.yaml

```yaml
version: 1
agent:
  name: frontend-developer
  extend: default  # Kế thừa agent mặc định tích hợp sẵn của Kimi
  system_prompt_path: ./system.md
  tools:
    - "kimi_cli.tools.shell:Shell"
    - "kimi_cli.tools.file:ReadFile"
    # ... tất cả công cụ mặc định
```

## Tạo lại

Sau khi sửa agent nguồn:

```bash
./scripts/convert.sh --tool kimi
./scripts/install.sh --tool kimi
```

## Xử lý sự cố

### Không tìm thấy tệp agent

Hãy chắc chắn bạn đã chạy `convert.sh` trước `install.sh`:

```bash
./scripts/convert.sh --tool kimi
```

### Không phát hiện được Kimi CLI

Bảo đảm `kimi` có trong PATH:

```bash
which kimi
kimi --version
```

### YAML không hợp lệ

Kiểm tra các tệp đã tạo:

```bash
python3 -c "import yaml; yaml.safe_load(open('integrations/kimi/frontend-developer/agent.yaml'))"
```
