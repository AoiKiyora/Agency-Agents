# Tích hợp bộ nhớ MCP

> Cho bất kỳ agent nào bộ nhớ bền vững giữa các phiên bằng Model Context Protocol (MCP).

## Tích hợp này làm gì

Mặc định, các agent trong The Agency bắt đầu mọi phiên từ con số không. Ngữ cảnh được chuyển thủ công bằng cách sao chép-dán giữa các agent và phiên. Một máy chủ bộ nhớ MCP thay đổi điều đó:

- **Bộ nhớ xuyên phiên**: Agent nhớ các quyết định, sản phẩm bàn giao và ngữ cảnh từ phiên trước
- **Bàn giao liền mạch**: Khi một agent bàn giao cho agent khác, agent nhận có thể nhớ lại chính xác những gì đã làm, không cần sao chép-dán
- **Rollback khi thất bại**: Khi kiểm tra QA không đạt hoặc một quyết định kiến trúc hóa ra sai, quay về trạng thái tốt đã biết thay vì làm lại từ đầu

## Thiết lập

Bạn cần một máy chủ MCP cung cấp các công cụ bộ nhớ: `remember`, `recall`, `rollback` và `search`. Thêm nó vào cấu hình MCP client của bạn (Claude Code, Cursor, v.v.):

```json
{
  "mcpServers": {
    "memory": {
      "command": "your-mcp-memory-server",
      "args": []
    }
  }
}
```

Bất kỳ máy chủ MCP nào cung cấp các công cụ `remember`, `recall`, `rollback` và `search` đều dùng được. Xem [hệ sinh thái MCP](https://modelcontextprotocol.io) để tìm các bản triển khai có sẵn.

## Cách thêm bộ nhớ cho một agent bất kỳ

Để bổ sung bộ nhớ bền vững cho agent hiện có, hãy thêm mục **Memory Integration** vào prompt của agent. Mục này chỉ dẫn agent dùng công cụ bộ nhớ MCP vào những thời điểm then chốt.

### Khuôn mẫu

```markdown
## Memory Integration

Khi bắt đầu một phiên:
- Nhớ lại ngữ cảnh liên quan từ các phiên trước, dùng vai trò của bạn và dự án hiện tại làm từ khóa tìm kiếm
- Xem lại các ký ức gắn thẻ tên agent của bạn để tiếp tục từ chỗ đã dừng

Khi đưa ra quyết định quan trọng hoặc hoàn thành sản phẩm bàn giao:
- Ghi nhớ quyết định hoặc sản phẩm với thẻ mô tả rõ (tên agent, dự án, chủ đề)
- Kèm đủ ngữ cảnh để một phiên sau, hoặc một agent khác, hiểu đã làm gì và vì sao

Khi bàn giao cho agent khác:
- Ghi nhớ sản phẩm bàn giao, gắn thẻ cho agent nhận
- Kèm thông tin bàn giao: bạn đã hoàn thành gì, còn gì chưa xong và agent tiếp theo cần biết gì

Khi có lỗi và cần phục hồi:
- Tìm trạng thái tốt gần nhất đã biết
- Dùng rollback để khôi phục về điểm đó thay vì xây lại từ đầu
```

### Agent dùng phần này thế nào

LLM sẽ tự động dùng công cụ bộ nhớ MCP khi nhận các chỉ dẫn này:

- `remember` — lưu một quyết định, sản phẩm hoặc ảnh chụp ngữ cảnh kèm thẻ
- `recall` — tìm ký ức liên quan theo từ khóa, thẻ hoặc độ tương đồng ngữ nghĩa
- `rollback` — quay về trạng thái trước khi có sự cố
- `search` — tìm ký ức cụ thể giữa các phiên và agent

Không phải sửa mã trong tệp agent. Không phải viết lệnh gọi API. Công cụ MCP lo mọi việc.

## Ví dụ: Nâng cấp Backend Architect

Xem [backend-architect-with-memory.md](backend-architect-with-memory.md) để có ví dụ hoàn chỉnh: agent Backend Architect tiêu chuẩn được thêm mục Memory Integration.

## Ví dụ: Quy trình dùng bộ nhớ

Xem [../../examples/workflow-with-memory.md](../../examples/workflow-with-memory.md) để có quy trình Startup MVP được bổ sung bộ nhớ bền vững, cho thấy các agent chuyển ngữ cảnh qua bộ nhớ thay vì sao chép-dán.

## Mẹo

- **Gắn thẻ nhất quán**: Dùng tên agent và tên dự án làm thẻ cho mọi ký ức. Nhờ vậy việc nhớ lại mới đáng tin cậy.
- **Để LLM quyết định điều gì quan trọng**: Chỉ dẫn bộ nhớ là định hướng, không phải quy tắc cứng. LLM sẽ tự xác định khi nào cần ghi nhớ và cần nhớ lại gì.
- **Rollback là tính năng đắt giá nhất**: Khi Reality Checker đánh trượt một sản phẩm, agent ban đầu có thể quay về checkpoint gần nhất thay vì cố hoàn tác thủ công.
