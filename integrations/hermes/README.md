# Plugin Hermes Agency Agents Router

Được tạo bởi `scripts/convert.sh --tool hermes`.

Tích hợp này cài một plugin Hermes duy nhất tên là `agency-agents-router` thay vì thêm hàng trăm skill được tạo vào `skills.external_dirs`. Hermes chỉ thấy một tập công cụ nhỏ, cố định khi khởi động, còn toàn bộ đội hình Agency được lưu trên đĩa trong `data/agents.json` và chỉ được tìm/nạp khi cần.

Số agent được tạo: 284

## Công cụ cung cấp cho Hermes

- `agency_agents_search` — tìm chuyên gia phù hợp theo truy vấn/bộ phận.
- `agency_agents_inspect` — xem metadata hoặc toàn bộ nội dung của một chuyên gia.
- `agency_agents_load` — soạn prompt của một chuyên gia cho tác vụ hiện tại.
- `agency_agents_delegate` — giao việc qua vòng đời subagent công khai của Hermes.

Mỗi công cụ được đăng ký với schema function-tool đầy đủ của Hermes, gồm tên, mô tả và `parameters` dạng JSON. Các tham số hiện có:

| Công cụ | Tham số |
| --- | --- |
| `agency_agents_search` | `query` (bắt buộc), tùy chọn `division` và `limit` |
| `agency_agents_inspect` | `agent` hoặc `slug`, tùy chọn `include_body` |
| `agency_agents_load` | `agent` hoặc `slug`, tùy chọn `task` |
| `agency_agents_delegate` | `agent` hoặc `slug`, `task` (bắt buộc) |

Luồng thông thường: tìm theo năng lực, lấy `slug` trả về, rồi xem, nạp hoặc giao việc cho chuyên gia đó. Bạn có thể yêu cầu Hermes làm điều này bằng ngôn ngữ tự nhiên; không cần gọi công cụ trực tiếp.

## Chỉ dẫn dùng chuyên gia cho Hermes

Khi một dự án Hermes cần chuyên gia của Agency, hãy yêu cầu rõ Hermes dùng plugin/router `agency-agents-router` và chỉ nạp những chuyên gia cần cho giai đoạn hiện tại. Đừng yêu cầu Hermes cài hoặc nạp trước toàn bộ đội hình Agency dưới dạng skill.

Chỉ dẫn dự án khuyến nghị:

```text
Dùng plugin agency-agents-router. Tìm trong đội hình Agency các chuyên gia phù hợp,
rồi chỉ nạp hoặc giao việc cho đúng những agent cần cho từng phần của dự án.
Với dự án đa lĩnh vực, hãy dùng nhiều chuyên gia được chọn lọc, nhưng vẫn định tuyến
khi cần: không nạp trước toàn bộ đội hình Agency và không thêm agency-agents vào
skills.external_dirs.
```

Ví dụ:

```text
Với bản build Data Swami này, hãy dùng plugin agency-agents-router để chọn các
chuyên gia Agency phù hợp. Tìm trước, rồi giao việc cho các agent được chọn như
frontend, backend, UX, QA, kỹ thuật dữ liệu và chiến lược sản phẩm khi cần. Nạp/giao
việc cho từng chuyên gia theo nhu cầu thay vì nạp mọi agent lúc khởi động.
```

## Cài đặt

```bash
./scripts/convert.sh --tool hermes
./scripts/install.sh --tool hermes
```

Trình cài đặt sao chép plugin đã tạo vào:

```text
${HERMES_HOME:-~/.hermes}/plugins/agency-agents-router
```

Sau đó nó bật `agency-agents-router` trong `plugins.enabled` của cấu hình Hermes. Nó **không** ghi vào `skills.external_dirs`.

Hãy khởi động lại Hermes hoặc mở phiên mới sau khi cài để plugin và schema công cụ của nó được nạp. Nếu Hermes hiển thị các công cụ này mà thiếu tham số đã nêu, hãy tạo và cài lại plugin từ bản checkout Agency Agents mới nhất, rồi khởi động lại Hermes.
