# Tích hợp Antigravity

Cài toàn bộ đội hình Agency dưới dạng skill của Antigravity. Mỗi agent có tiền tố `agency-` để tránh xung đột với skill có sẵn.

## Cài đặt

```bash
./scripts/install.sh --tool antigravity
```

Lệnh này sao chép tệp từ `integrations/antigravity/` vào `~/.gemini/config/skills/` (toàn cục). Với skill theo phạm vi dự án, Antigravity cũng đọc `<project>/.agents/skills/`.

## Kích hoạt skill

Trong Antigravity, kích hoạt agent bằng slug của nó:

```
Dùng skill agency-frontend-developer để review component này.
```

Slug có dạng `agency-<agent-name>`, ví dụ:
- `agency-frontend-developer`
- `agency-backend-architect`
- `agency-reality-checker`
- `agency-growth-hacker`

## Tạo lại

Sau khi sửa agent, hãy tạo lại tệp skill:

```bash
./scripts/convert.sh --tool antigravity
```

## Định dạng tệp

Mỗi skill là một tệp `SKILL.md` có frontmatter tương thích với Antigravity:

```yaml
---
name: agency-frontend-developer
description: Expert frontend developer specializing in...
risk: low
source: community
date_added: '2026-03-08'
---
```
