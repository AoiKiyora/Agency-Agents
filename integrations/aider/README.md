# Tích hợp Aider

`CONVENTIONS.md` là mục lục đội hình: tên từng agent, công dụng, bộ phận và đường dẫn đến chỉ dẫn đầy đủ của nó.

## Vì sao dùng mục lục thay vì nội dung agent

Aider giữ tệp quy ước trong ngữ cảnh suốt cả phiên; đó chính là mục đích của tệp này. Nội dung các agent cộng lại khoảng 4 triệu ký tự, tức chừng một triệu token, nên một tệp quy ước chứa tất cả sẽ tự nó lấp đầy cửa sổ ngữ cảnh của hầu hết mô hình và chẳng còn mấy chỗ cho mã của bạn và cuộc trò chuyện.

Mục lục dài khoảng 100.000 ký tự (~25k token). Hãy nạp nó ở chế độ chỉ đọc để aider đánh dấu là có thể cache, và chỉ kéo chỉ dẫn đầy đủ của từng agent vào khi thật sự cần.

## Cài đặt

```bash
# Chạy từ thư mục gốc dự án
cd /your/project
/path/to/Agency-Agents/scripts/install.sh --tool aider
```

## Dùng một agent

Thường chỉ cần gọi tên agent là đủ, vì mô tả của nó đã có trong ngữ cảnh:

```
Dùng agent Frontend Developer để tái cấu trúc component này.
```

Khi cần chỉ dẫn đầy đủ của agent, hãy đọc tệp của nó vào phiên. Mục lục cho bạn đường dẫn:

```
/read-only /path/to/Agency-Agents/engineering/engineering-frontend-developer.md
```

## Dùng thủ công

```bash
aider --read CONVENTIONS.md
```

`--read` đánh dấu tệp là chỉ đọc và cho phép aider cache nó khi bật prompt caching, nhờ vậy mục lục không bị gửi lại ở mỗi lượt.

## Tạo lại

```bash
./scripts/convert.sh --tool aider
```
