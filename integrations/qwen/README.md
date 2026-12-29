# Tích hợp Qwen Code

Qwen Code dùng các tệp SubAgent `.md` theo phạm vi dự án trong `.qwen/agents/`.

Các tệp được tạo từ `scripts/convert.sh --tool qwen`, lệnh này ghi một tệp Markdown SubAgent cho mỗi agent vào `integrations/qwen/agents/`.

## Yêu cầu

Qwen Code **0.25.1 trở lên**. Các bản cũ hơn coi mọi `${name}` trong prompt của SubAgent là giá trị cần điền và từ chối khởi chạy agent khi không có giá trị ("Missing context values for the following keys: …"). Một số agent có `${name}` trong ví dụ mã nên không khởi chạy được trên những bản đó. Từ 0.25.1, Qwen giữ nguyên mọi `${name}` mà nó không điền.

Qwen có điền ba tên: `${task_prompt}`, `${hook_context}` và `${external_inputs_override}`. `scripts/lint-agents.sh` không cho phép chúng xuất hiện trong nội dung agent, nên không có văn bản agent nào bị thay thế khi khởi chạy.

## Tạo tệp

Từ thư mục gốc của kho:

```bash
./scripts/convert.sh --tool qwen
```

## Cài đặt

Chạy trình cài đặt từ thư mục gốc dự án đích:

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool qwen
```

Lệnh này sao chép các tệp SubAgent đã tạo vào:

```text
.qwen/agents/
```

## Làm mới trong Qwen Code

Sau khi cài:

- chạy `/agents manage` trong Qwen Code để làm mới danh sách agent, hoặc
- khởi động lại phiên Qwen Code hiện tại

## Lưu ý

- Qwen Code dùng phạm vi dự án, không phải phạm vi thư mục home
- Tệp Qwen được tạo dùng frontmatter tối giản: `name`, `description` và `tools` tùy chọn
- Nếu bạn cập nhật agent trong kho này, hãy tạo lại đầu ra Qwen trước khi cài lại
