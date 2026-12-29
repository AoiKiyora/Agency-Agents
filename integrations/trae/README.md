# Tích hợp Trae

Cài toàn bộ đội hình Agency dưới dạng skill của [Trae](https://www.trae.ai). Mỗi agent có tiền tố `agency-` để tránh xung đột với skill riêng của bạn.

## Cài đặt

```bash
./scripts/install.sh --tool trae
```

Lệnh này sao chép tệp từ `integrations/trae/` vào `~/.trae/skills/` (cho toàn người dùng). Trae CN giữ skill người dùng trong `~/.trae-cn/skills/`; trình cài đặt dùng thư mục đó khi có `~/.trae-cn` mà không có `~/.trae`.

Với skill theo phạm vi dự án, chạy trình cài đặt từ thư mục gốc dự án, dùng đường dẫn đầy đủ đến bản sao kho này trên máy bạn:

```bash
TRAE_SKILLS_DIR=.trae/skills /path/to/Agency-Agents/scripts/install.sh --tool trae
```

Trae chỉ nạp skill dự án từ những thư mục bạn tin cậy. Nếu chúng không xuất hiện, hãy kiểm tra dự án có đang mở ở Restricted Mode không. Trong dự án chưa được tin cậy, các bản sao này còn che các skill toàn người dùng cùng tên.

`TRAE_SKILLS_DIR` ghi đè đích mặc định, còn `--path` ghi đè cả hai.

Để cài ít skill hơn, hãy chọn bộ phận:

```bash
./scripts/install.sh --tool trae --division engineering
```

Lệnh này không gỡ các skill bạn đã cài.

## Dùng một skill

Trae nạp skill từ các thư mục bên dưới. Trong khung chat, gõ `/` rồi chọn:

```
/agency-frontend-developer Hãy review component này.
```

Slug có dạng `agency-<agent-name>`, ví dụ:
- `agency-frontend-developer`
- `agency-backend-architect`
- `agency-reality-checker`
- `agency-growth-hacker`

## Tạo lại

Sau khi sửa agent, hãy tạo lại tệp skill:

```bash
./scripts/convert.sh --tool trae
```

## Định dạng tệp

Mỗi skill là một thư mục chứa tệp `SKILL.md` có frontmatter Agent-Skills chuẩn (`name` và `description`) và phần thân là persona của agent:

```markdown
---
name: 'agency-frontend-developer'
description: 'Expert frontend developer specializing in modern web technologies, React/Vue/Angular frameworks, UI implementation, and performance optimization'
---
...nội dung agent...
```

Tệp này giống từng byte với đầu ra skill của Antigravity, Osaurus và DeepSeek Harness (định dạng `skill-md`).

## Các thư mục skill mà Trae đọc

| Phạm vi | Trae | Trae CN |
|---|---|---|
| dự án | `<project>/.trae/skills` | `<project>/.trae/skills` |
| người dùng | `~/.trae/skills` | `~/.trae-cn/skills` |
