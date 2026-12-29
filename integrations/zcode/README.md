# Tích hợp ZCode

[ZCode](https://z.ai) là bộ khung agent lập trình dựa trên GLM của Z.ai. Mỗi agent được kết xuất thành một tệp Markdown độc lập có frontmatter `name` và `description`, để ZCode phát hiện từ thư mục agent của nó.

Các tệp được tạo từ `scripts/convert.sh --tool zcode`, lệnh này ghi một tệp Markdown cho mỗi agent vào `integrations/zcode/agents/`. Các tệp đó không được commit (xem `.gitignore`); hãy tạo lại trên máy bạn.

## Tạo tệp

Từ thư mục gốc của kho:

```bash
./scripts/convert.sh --tool zcode
```

## Cài đặt

Chạy trình cài đặt từ thư mục đích:

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool zcode
```

Agent được cài vào `~/.zcode/agents/<slug>.md` (phạm vi người dùng), thư mục mà ZCode đọc subagent. Dùng `--division` / `--agent` để cài một phần, hoặc đặt `ZCODE_AGENTS_DIR` để đổi đích.
