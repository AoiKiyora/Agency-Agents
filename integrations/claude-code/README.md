# Tích hợp Claude Code

The Agency được xây dựng cho Claude Code. Không cần chuyển đổi: agent hoạt động trực tiếp với định dạng `.md` + frontmatter YAML hiện có.

## Cài đặt

```bash
# Sao chép tất cả agent vào thư mục agent của Claude Code
./scripts/install.sh --tool claude-code

# Hoặc tự sao chép một nhóm
cp engineering/*.md ~/.claude/agents/
```

## Kích hoạt agent

Trong bất kỳ phiên Claude Code nào, hãy gọi agent theo tên:

```
Kích hoạt Frontend Developer và giúp tôi xây dựng một component React.
```

```
Dùng agent Reality Checker để xác minh tính năng này đã sẵn sàng cho production.
```

## Danh mục agent

Agent được sắp xếp theo bộ phận. Xem [README chính](../../README.md) để biết toàn bộ đội hình Agency.
