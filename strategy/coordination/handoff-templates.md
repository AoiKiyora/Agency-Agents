# 📋 Mẫu bàn giao NEXUS

> Mẫu chuẩn hóa cho mọi kiểu bàn giao giữa các agent trong pipeline NEXUS. Bàn giao nhất quán giúp tránh mất ngữ cảnh, nguyên nhân số 1 khiến phối hợp đa agent thất bại.

---

## 1. Mẫu bàn giao tiêu chuẩn

Dùng cho mọi việc chuyển giao công việc giữa các agent.

```markdown
# Tài liệu bàn giao NEXUS

## Thông tin chung
| Trường | Giá trị |
|-------|-------|
| **Từ** | [Tên agent] ([Bộ phận]) |
| **Đến** | [Tên agent] ([Bộ phận]) |
| **Giai đoạn** | Giai đoạn [N] — [Tên giai đoạn] |
| **Tham chiếu tác vụ** | [Mã tác vụ từ backlog của Sprint Prioritizer] |
| **Ưu tiên** | [Nguy cấp / Cao / Trung bình / Thấp] |
| **Thời điểm** | [YYYY-MM-DDTHH:MM:SSZ] |

## Ngữ cảnh
**Dự án**: [Tên dự án]
**Trạng thái hiện tại**: [Những gì đã hoàn thành — nêu cụ thể]
**Tệp liên quan**:
- [file/path/1] — [nội dung của tệp]
- [file/path/2] — [nội dung của tệp]
**Phụ thuộc**: [Công việc này cần điều gì hoàn thành trước]
**Ràng buộc**: [Ràng buộc kỹ thuật, thời gian hoặc nguồn lực]

## Yêu cầu sản phẩm bàn giao
**Cần gì**: [Mô tả sản phẩm cụ thể, đo lường được]
**Tiêu chí nghiệm thu**:
- [ ] [Tiêu chí 1 — đo lường được]
- [ ] [Tiêu chí 2 — đo lường được]
- [ ] [Tiêu chí 3 — đo lường được]
**Tài liệu tham khảo**: [Liên kết đến đặc tả, thiết kế, công việc trước]

## Kỳ vọng chất lượng
**Phải đạt**: [Tiêu chí chất lượng cụ thể cho sản phẩm này]
**Bằng chứng cần có**: [Bằng chứng hoàn thành trông như thế nào]
**Bàn giao tiếp cho**: [Ai nhận đầu ra và cần định dạng nào]
```

---

## 2. Vòng phản hồi QA — PASS

Dùng khi Evidence Collector hoặc agent QA khác phê duyệt tác vụ.

```markdown
# Kết luận QA NEXUS: PASS ✅

## Tác vụ
| Trường | Giá trị |
|-------|-------|
| **Mã tác vụ** | [ID] |
| **Mô tả tác vụ** | [Mô tả] |
| **Agent lập trình** | [Tên agent] |
| **Agent QA** | [Tên agent] |
| **Lần thử** | [N] trên 3 |
| **Thời điểm** | [YYYY-MM-DDTHH:MM:SSZ] |

## Kết luận: PASS

## Bằng chứng
**Ảnh chụp màn hình**:
- Desktop (1920x1080): [tên tệp/đường dẫn]
- Máy tính bảng (768x1024): [tên tệp/đường dẫn]
- Di động (375x667): [tên tệp/đường dẫn]

**Xác minh chức năng**:
- [x] [Tiêu chí nghiệm thu 1] — đã xác minh
- [x] [Tiêu chí nghiệm thu 2] — đã xác minh
- [x] [Tiêu chí nghiệm thu 3] — đã xác minh

**Nhất quán thương hiệu**: Đã xác minh — màu, kiểu chữ, khoảng cách khớp hệ thống thiết kế
**Khả năng tiếp cận**: Đã xác minh — điều hướng bàn phím, tỷ lệ tương phản, HTML ngữ nghĩa
**Hiệu năng**: [Thời gian tải đo được] — trong khoảng chấp nhận được

## Ghi chú
[Nhận xét, gợi ý nhỏ cho cải tiến sau này hoặc điểm đáng khen]

## Hành động kế tiếp
→ Agents Orchestrator: Đánh dấu tác vụ hoàn thành, chuyển sang tác vụ kế tiếp trong backlog
```

---

## 3. Vòng phản hồi QA — FAIL

Dùng khi Evidence Collector hoặc agent QA khác từ chối tác vụ.

```markdown
# Kết luận QA NEXUS: FAIL ❌

## Tác vụ
| Trường | Giá trị |
|-------|-------|
| **Mã tác vụ** | [ID] |
| **Mô tả tác vụ** | [Mô tả] |
| **Agent lập trình** | [Tên agent] |
| **Agent QA** | [Tên agent] |
| **Lần thử** | [N] trên 3 |
| **Thời điểm** | [YYYY-MM-DDTHH:MM:SSZ] |

## Kết luận: FAIL

## Vấn đề phát hiện

### Vấn đề 1: [Loại] — [Mức độ: Nguy cấp/Cao/Trung bình/Thấp]
**Mô tả**: [Mô tả chính xác vấn đề]
**Mong đợi**: [Điều nên xảy ra theo tiêu chí nghiệm thu]
**Thực tế**: [Điều thật sự xảy ra]
**Bằng chứng**: [Tên tệp ảnh chụp hoặc đầu ra kiểm thử]
**Hướng dẫn sửa**: [Chỉ dẫn cụ thể, thực hiện được để khắc phục]
**Tệp cần sửa**: [Đường dẫn tệp chính xác]

### Vấn đề 2: [Loại] — [Mức độ]
**Mô tả**: [...]
**Mong đợi**: [...]
**Thực tế**: [...]
**Bằng chứng**: [...]
**Hướng dẫn sửa**: [...]
**Tệp cần sửa**: [...]

[Tiếp tục cho mọi vấn đề phát hiện được]

## Tình trạng tiêu chí nghiệm thu
- [x] [Tiêu chí 1] — đạt
- [ ] [Tiêu chí 2] — KHÔNG ĐẠT (xem Vấn đề 1)
- [ ] [Tiêu chí 3] — KHÔNG ĐẠT (xem Vấn đề 2)

## Hướng dẫn thử lại
**Cho agent lập trình**:
1. CHỈ sửa các vấn đề liệt kê ở trên
2. KHÔNG đưa vào tính năng hay thay đổi mới
3. Nộp lại cho QA khi đã xử lý mọi vấn đề
4. Đây là lần thử [N] trên tối đa 3

**Nếu lần thử 3 không đạt**: Tác vụ sẽ được chuyển cấp đến Agents Orchestrator
```

---

## 4. Báo cáo chuyển cấp

Dùng khi tác vụ vượt quá 3 lần thử lại.

```markdown
# Báo cáo chuyển cấp NEXUS 🚨

## Tác vụ
| Trường | Giá trị |
|-------|-------|
| **Mã tác vụ** | [ID] |
| **Mô tả tác vụ** | [Mô tả] |
| **Agent lập trình** | [Tên agent] |
| **Agent QA** | [Tên agent] |
| **Số lần thử đã dùng** | 3/3 |
| **Chuyển cấp đến** | [Agents Orchestrator / Studio Producer] |
| **Thời điểm** | [YYYY-MM-DDTHH:MM:SSZ] |

## Lịch sử thất bại

### Lần thử 1
- **Vấn đề phát hiện**: [Tóm tắt]
- **Bản sửa đã áp dụng**: [Lập trình viên đã thay đổi gì]
- **Kết quả**: FAIL — [Vì sao vẫn không đạt]

### Lần thử 2
- **Vấn đề phát hiện**: [Tóm tắt]
- **Bản sửa đã áp dụng**: [Lập trình viên đã thay đổi gì]
- **Kết quả**: FAIL — [Vì sao vẫn không đạt]

### Lần thử 3
- **Vấn đề phát hiện**: [Tóm tắt]
- **Bản sửa đã áp dụng**: [Lập trình viên đã thay đổi gì]
- **Kết quả**: FAIL — [Vì sao vẫn không đạt]

## Phân tích nguyên nhân gốc
**Vì sao tác vụ liên tục thất bại**: [Phân tích vấn đề nền tảng]
**Vấn đề hệ thống**: [Đây là trường hợp đơn lẻ hay khuôn mẫu?]
**Đánh giá độ phức tạp**: [Phạm vi tác vụ có hợp lý không?]

## Hướng giải quyết khuyến nghị
- [ ] **Giao lại** cho agent lập trình khác ([agent đề xuất])
- [ ] **Chia nhỏ** thành các tác vụ con ([cách chia đề xuất])
- [ ] **Sửa cách tiếp cận** — cần thay đổi kiến trúc/thiết kế
- [ ] **Chấp nhận** trạng thái hiện tại với các hạn chế được ghi lại
- [ ] **Hoãn** sang sprint sau

## Đánh giá tác động
**Đang chặn**: [Những tác vụ khác bị chặn vì việc này]
**Tác động tiến độ**: [Ảnh hưởng thế nào đến lịch tổng thể]
**Tác động chất lượng**: [Phải thỏa hiệp gì về chất lượng nếu chấp nhận trạng thái hiện tại]

## Quyết định cần có
**Người quyết định**: [Agents Orchestrator / Studio Producer]
**Hạn chót**: [Khi nào cần quyết định để tránh chậm thêm]
```

---

## 5. Bàn giao qua cổng giai đoạn

Dùng khi chuyển giữa các giai đoạn NEXUS.

```markdown
# Bàn giao qua cổng giai đoạn NEXUS

## Chuyển tiếp
| Trường | Giá trị |
|-------|-------|
| **Từ giai đoạn** | Giai đoạn [N] — [Tên] |
| **Đến giai đoạn** | Giai đoạn [N+1] — [Tên] |
| **Người giữ cổng** | [Tên (các) agent] |
| **Kết quả qua cổng** | [ĐẠT / KHÔNG ĐẠT] |
| **Thời điểm** | [YYYY-MM-DDTHH:MM:SSZ] |

## Kết quả theo tiêu chí cổng
| # | Tiêu chí | Ngưỡng | Kết quả | Bằng chứng |
|---|-----------|-----------|--------|----------|
| 1 | [Tiêu chí] | [Ngưỡng] | ✅ PASS / ❌ FAIL | [Tham chiếu bằng chứng] |
| 2 | [Tiêu chí] | [Ngưỡng] | ✅ PASS / ❌ FAIL | [Tham chiếu bằng chứng] |
| 3 | [Tiêu chí] | [Ngưỡng] | ✅ PASS / ❌ FAIL | [Tham chiếu bằng chứng] |

## Tài liệu mang theo
1. [Tên tài liệu] — [Mục đích cho giai đoạn tiếp theo]
2. [Tên tài liệu] — [Mục đích cho giai đoạn tiếp theo]
3. [Tên tài liệu] — [Mục đích cho giai đoạn tiếp theo]

## Ràng buộc chính cho giai đoạn kế tiếp
- [Ràng buộc 1 từ kết quả giai đoạn này]
- [Ràng buộc 2 từ kết quả giai đoạn này]

## Kích hoạt agent cho giai đoạn kế tiếp
| Agent | Vai trò | Ưu tiên |
|-------|------|----------|
| [Agent 1] | [Vai trò ở giai đoạn kế tiếp] | [Ngay lập tức / Ngày 2 / Khi cần] |
| [Agent 2] | [Vai trò ở giai đoạn kế tiếp] | [Ngay lập tức / Ngày 2 / Khi cần] |

## Rủi ro mang theo
| Rủi ro | Mức độ | Giảm thiểu | Phụ trách |
|------|----------|------------|-------|
| [Rủi ro] | [P0-P3] | [Kế hoạch giảm thiểu] | [Agent] |
```

---

## 6. Bàn giao sprint

Dùng ở ranh giới giữa các sprint.

```markdown
# Bàn giao sprint NEXUS

## Tóm tắt sprint
| Trường | Giá trị |
|-------|-------|
| **Sprint** | [Số] |
| **Thời lượng** | [Ngày bắt đầu] → [Ngày kết thúc] |
| **Mục tiêu sprint** | [Phát biểu mục tiêu] |
| **Velocity** | [Kế hoạch] / [Thực tế] story point |

## Tình trạng hoàn thành
| Mã tác vụ | Mô tả | Trạng thái | Số lần QA | Ghi chú |
|---------|-------------|--------|-------------|-------|
| [ID] | [Mô tả] | ✅ Hoàn thành | [N] | [Ghi chú] |
| [ID] | [Mô tả] | ✅ Hoàn thành | [N] | [Ghi chú] |
| [ID] | [Mô tả] | ⚠️ Chuyển sang sprint sau | [N] | [Lý do] |

## Chỉ số chất lượng
- **Tỷ lệ đạt QA lần đầu**: [X]%
- **Số lần thử lại trung bình**: [N]
- **Tác vụ hoàn thành**: [X/Y]
- **Story point đã bàn giao**: [N]

## Chuyển sang sprint kế tiếp
| Mã tác vụ | Mô tả | Lý do | Ưu tiên |
|---------|-------------|--------|----------|
| [ID] | [Mô tả] | [Vì sao chưa hoàn thành] | [Điểm RICE] |

## Bài học từ retrospective
**Điều đã làm tốt**: [Thành công chính]
**Điều cần cải thiện**: [Cải tiến chính]
**Việc cần làm**: [Thay đổi cụ thể cho sprint kế tiếp]

## Xem trước sprint kế tiếp
**Mục tiêu sprint**: [Mục tiêu đề xuất]
**Tác vụ chính**: [Hạng mục ưu tiên hàng đầu]
**Phụ thuộc**: [Phụ thuộc giữa các đội]
```

---

## 7. Bàn giao sự cố

Dùng trong quá trình ứng phó sự cố.

```markdown
# Bàn giao sự cố NEXUS

## Sự cố
| Trường | Giá trị |
|-------|-------|
| **Mức độ** | [P0 / P1 / P2 / P3] |
| **Phát hiện bởi** | [Agent hoặc hệ thống] |
| **Thời điểm phát hiện** | [Thời điểm] |
| **Giao cho** | [Tên agent] |
| **Trạng thái** | [Đang điều tra / Đang giảm thiểu / Đã giải quyết / Post-mortem] |

## Mô tả
**Điều đã xảy ra**: [Mô tả rõ ràng về sự cố]
**Tác động**: [Ai/cái gì bị ảnh hưởng và nghiêm trọng đến đâu]
**Dòng thời gian**:
- [HH:MM] — [Sự kiện]
- [HH:MM] — [Sự kiện]
- [HH:MM] — [Sự kiện]

## Trạng thái hiện tại
**Hệ thống bị ảnh hưởng**: [Danh sách]
**Có cách tạm khắc phục**: [Có/Không — mô tả nếu có]
**Dự kiến giải quyết**: [Ước lượng thời gian]

## Hành động đã thực hiện
1. [Hành động đã làm và kết quả]
2. [Hành động đã làm và kết quả]

## Ngữ cảnh bàn giao
**Cho người ứng phó kế tiếp**:
- [Những gì đã thử]
- [Những gì chưa thử]
- [Nguyên nhân gốc nghi ngờ]
- [Log/chỉ số liên quan cần kiểm tra]

## Truyền thông với các bên liên quan
**Cập nhật gần nhất đã gửi**: [Thời điểm]
**Hạn cập nhật kế tiếp**: [Thời điểm]
**Kênh liên lạc**: [Nơi đăng cập nhật]
```

---

## Hướng dẫn sử dụng

| Tình huống | Mẫu cần dùng |
|-----------|----------------|
| Giao việc cho agent khác | Bàn giao tiêu chuẩn (#1) |
| QA phê duyệt tác vụ | QA PASS (#2) |
| QA từ chối tác vụ | QA FAIL (#3) |
| Tác vụ vượt quá 3 lần thử lại | Báo cáo chuyển cấp (#4) |
| Chuyển giữa các giai đoạn | Bàn giao qua cổng giai đoạn (#5) |
| Kết thúc sprint | Bàn giao sprint (#6) |
| Sự cố hệ thống | Bàn giao sự cố (#7) |
