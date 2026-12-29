# Tích hợp DeepSeek Harness

Cài toàn bộ đội hình Agency dưới dạng skill của DeepSeek Harness (DSH). Mỗi agent có tiền tố `agency-` để tránh xung đột với skill tích hợp sẵn.

## Cài đặt

```bash
./scripts/install.sh --tool dsh
```

Lệnh này sao chép tệp từ `integrations/dsh/` vào `${DSH_HOME:-$HOME/.dsh}/skills/` (cho toàn người dùng). Hãy đặt `DSH_HOME` nếu cấu hình Harness của bạn nằm ở nơi khác. Với skill theo phạm vi dự án, chạy trình cài đặt với `DSH_SKILLS_DIR=.dsh/skills` từ thư mục gốc dự án; thiết lập cụ thể này được ưu tiên hơn `DSH_HOME`, và DSH tự động đọc `<project>/.dsh/skills/`.

> DSH phát hiện skill trực tiếp (theo dõi các thư mục gốc): skill mới, đổi tên hoặc bị xóa sẽ xuất hiện trong danh mục kế tiếp mà không cần khởi động lại. Không phải sửa tệp cấu hình nào.

## Kích hoạt skill

Trong DSH, mặc định cả người dùng lẫn mô hình đều gọi được skill. Kích hoạt agent bằng lệnh gạch chéo hoặc bằng tên trong cuộc trò chuyện:

```
/agency-frontend-developer hãy review component React này
```

hoặc:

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
./scripts/convert.sh --tool dsh
```

## Định dạng tệp

Mỗi skill là một tệp `SKILL.md` có frontmatter Agent-Skills chuẩn (bắt buộc `name` và `description`, tên theo kebab-case nghiêm ngặt) và phần thân là persona của agent:

```markdown
---
name: 'agency-frontend-developer'
description: 'Expert frontend developer specializing in modern web technologies, React/Vue/Angular frameworks, UI implementation, and performance optimization'
---
...nội dung agent...
```

Tệp này giống từng byte với đầu ra skill của Antigravity và Osaurus (định dạng `skill-md`), nên ứng dụng Agency Agents hiển thị được trực tiếp.

## Các thư mục skill mà DSH quét

| Ưu tiên | Nguồn | Đường dẫn |
|---|---|---|
| 100 | dự án | `<project>/.dsh/skills` |
| 200 | dự án | `<project>/.agents/skills` |
| 300 | tùy chỉnh | cấu hình `customSkillDirs` |
| 400 | người dùng | `${DSH_HOME:-$HOME/.dsh}/skills` (nơi cài mặc định) |
| 500 | người dùng | `~/.agents/skills` |

Skill dự án (hạng 100/200) che skill người dùng (hạng 400/500) cùng tên, nên bản cài trong dự án sẽ ghi đè bản toàn người dùng đối với dự án đó.
