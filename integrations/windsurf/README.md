# Tích hợp Windsurf

Toàn bộ đội hình Agency được gộp thành một tệp `.windsurfrules` duy nhất. Quy tắc có **phạm vi dự án**, hãy cài chúng từ thư mục gốc dự án.

## Cài đặt

```bash
# Chạy từ thư mục gốc dự án
cd /your/project
/path/to/Agency-Agents/scripts/install.sh --tool windsurf
```

## Kích hoạt agent

Trong Windsurf, nhắc đến agent theo tên trong prompt:

```
Dùng agent Frontend Developer để xây dựng component này.
```

## Tạo lại

```bash
./scripts/convert.sh --tool windsurf
```
