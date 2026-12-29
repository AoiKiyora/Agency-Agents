# Ví dụ

Thư mục này chứa các đầu ra mẫu, cho thấy cách điều phối các agent của agency cùng nhau xử lý những nhiệm vụ thực tế.

## Vì sao có thư mục này

Kho Agency-Agents định nghĩa hàng trăm agent chuyên biệt về kỹ thuật, thiết kế, marketing, sản phẩm, hỗ trợ, điện toán không gian, quản lý dự án và nhiều lĩnh vực khác. Nhưng chỉ riêng định nghĩa agent thì chưa cho thấy điều gì xảy ra khi bạn **triển khai tất cả cùng lúc** cho một nhiệm vụ duy nhất.

Các ví dụ này trả lời câu hỏi: *"Khi cả agency cùng hợp tác thì thực sự trông như thế nào?"*

## Nội dung

### [nexus-spatial-discovery.md](./nexus-spatial-discovery.md)

**Nội dung:** Một bài tập khám phá sản phẩm hoàn chỉnh, trong đó 8 agent làm việc song song để đánh giá một cơ hội phần mềm và tạo ra kế hoạch thống nhất.

**Kịch bản:** Nghiên cứu trên web xác định một cơ hội ở giao điểm giữa điều phối agent AI và điện toán không gian. Sau đó toàn bộ agency được triển khai cùng lúc để tạo ra:

- Kiểm chứng thị trường và phân tích cạnh tranh
- Kiến trúc kỹ thuật (thiết kế hệ thống 8 dịch vụ với schema SQL đầy đủ)
- Chiến lược thương hiệu và nhận diện hình ảnh
- Kế hoạch đưa ra thị trường và tăng trưởng
- Bản thiết kế vận hành hỗ trợ khách hàng
- Kế hoạch nghiên cứu UX với persona và bản đồ hành trình
- Kế hoạch thực thi dự án 35 tuần với 65 ticket sprint
- Đặc tả kiến trúc giao diện không gian

**Agent được dùng:**
| Agent | Vai trò |
|-------|------|
| Product Trend Researcher | Kiểm chứng thị trường, bối cảnh cạnh tranh |
| Backend Architect | Kiến trúc hệ thống, mô hình dữ liệu, thiết kế API |
| Brand Guardian | Định vị, nhận diện hình ảnh, đặt tên |
| Growth Hacker | Chiến lược GTM, định giá, kế hoạch ra mắt |
| Support Responder | Các cấp hỗ trợ, onboarding, cộng đồng |
| UX Researcher | Persona, bản đồ hành trình, nguyên tắc thiết kế |
| Project Shepherd | Kế hoạch giai đoạn, sprint, sổ đăng ký rủi ro |
| XR Interface Architect | Đặc tả UI không gian |

**Điểm mấu chốt:** Cả 8 agent chạy song song và tạo ra các kế hoạch mạch lạc, tham chiếu lẫn nhau mà không tốn công phối hợp. Kết quả cho thấy khả năng của agency khi đi từ "tìm một cơ hội" đến "đây là bản thiết kế đầy đủ" trong một phiên duy nhất.

## Thêm ví dụ mới

Nếu bạn thực hiện một bài tập đa agent thú vị, hãy cân nhắc thêm vào đây. Ví dụ tốt cho thấy:

- Nhiều agent hợp tác vì một mục tiêu chung
- Phạm vi năng lực rộng của agency
- Khả năng áp dụng định nghĩa agent vào thực tế
