# Tích hợp OpenClaw

Agent OpenClaw được cài thành các workspace chứa tệp `SOUL.md`, `AGENTS.md` và `IDENTITY.md`. Trình cài đặt sao chép từng workspace vào `~/.openclaw/agency-agents/` và đăng ký nó khi có CLI `openclaw`.

Trước khi cài, hãy tạo các workspace OpenClaw:

```bash
./scripts/convert.sh --tool openclaw
```

## Cài đặt

```bash
./scripts/install.sh --tool openclaw
```

## Kích hoạt agent

Sau khi cài, agent có sẵn theo `agentId` trong các phiên OpenClaw.

Nếu gateway OpenClaw đang chạy, hãy khởi động lại nó sau khi cài:

```bash
openclaw gateway restart
```

## Tạo lại

```bash
./scripts/convert.sh --tool openclaw
```
