# Tích hợp GitHub Copilot

The Agency hoạt động ngay với GitHub Copilot. Không cần chuyển đổi: agent dùng định dạng `.md` + frontmatter YAML hiện có.

## Cài đặt

```bash
# Sao chép tất cả agent vào các thư mục agent của GitHub Copilot
./scripts/install.sh --tool copilot

# Hoặc tự sao chép một nhóm
cp engineering/*.md ~/.github/agents/
cp engineering/*.md ~/.copilot/agents/
```

## Kích hoạt agent

Trong bất kỳ phiên GitHub Copilot nào, hãy gọi agent theo tên:

```
Kích hoạt Frontend Developer và giúp tôi xây dựng một component React.
```

```
Dùng agent Reality Checker để xác minh tính năng này đã sẵn sàng cho production.
```

## Danh mục agent

Agent được sắp xếp theo bộ phận. Xem [README chính](../../README.md) để biết toàn bộ đội hình hiện tại.
