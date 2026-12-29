# Tích hợp Cursor

Chuyển toàn bộ đội hình Agency thành tệp quy tắc `.mdc` của Cursor. Quy tắc có **phạm vi dự án**, hãy cài chúng từ thư mục gốc dự án.

## Cài đặt

```bash
# Chạy từ thư mục gốc dự án
cd /your/project
/path/to/Agency-Agents/scripts/install.sh --tool cursor
```

Lệnh này tạo các tệp `.cursor/rules/<agent-slug>.mdc` trong dự án của bạn.

## Kích hoạt quy tắc

Trong Cursor, nhắc đến agent trong prompt:

```
@frontend-developer Hãy review component React này về vấn đề hiệu năng.
```

Hoặc luôn bật một quy tắc bằng cách sửa frontmatter của nó:

```yaml
---
description: Expert frontend developer...
globs: "**/*.tsx,**/*.ts"
alwaysApply: true
---
```

## Tạo lại

```bash
./scripts/convert.sh --tool cursor
```
