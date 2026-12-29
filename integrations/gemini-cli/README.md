# Tích hợp Gemini CLI

Đóng gói tất cả agent của Agency thành subagent của Gemini CLI. Các agent này được cài vào `~/.gemini/agents/`.

## Cài đặt

```bash
# Tạo tệp agent cho Gemini CLI trước
./scripts/convert.sh --tool gemini-cli

# Sau đó cài chúng vào ~/.gemini/agents/
./scripts/install.sh --tool gemini-cli
```

## Dùng một agent

Trong Gemini CLI, nhắc đến agent theo tên trong prompt:

```
Dùng agent frontend-developer để giúp tôi xây dựng UI này.
```

Hoặc gọi thẳng agent nếu phiên bản Gemini CLI của bạn hỗ trợ:

```bash
gemini --agent frontend-developer "Tôi nên cấu trúc component React này thế nào?"
```

## Cấu trúc

```
~/.gemini/agents/
  frontend-developer.md
  backend-architect.md
  reality-checker.md
  ...
```

## Tạo lại

```bash
./scripts/convert.sh --tool gemini-cli
```
