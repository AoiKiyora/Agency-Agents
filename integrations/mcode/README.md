# Tích hợp MiniMax Code

[MiniMax Code](https://code.minimax.io) (`mcode`) tự phát hiện các tệp Agent-Skills `SKILL.md`. Mỗi agent có tiền tố `agency-` và được cài thành skill mà bạn dùng bằng `/agency-<slug>`.

Các tệp được tạo từ `scripts/convert.sh --tool mcode`, lệnh này ghi một `agency-<slug>/SKILL.md` cho mỗi agent vào `integrations/mcode/`. Các tệp đó không được commit (xem `.gitignore`); hãy tạo lại trên máy bạn.

## Tạo tệp

Từ thư mục gốc của kho:

```bash
./scripts/convert.sh --tool mcode
```

## Cài đặt

Cho toàn người dùng, vào `${MINIMAX_DATA_DIR:-~/.minimax}/skills/`:

```bash
./scripts/install.sh --tool mcode
```

Nếu bạn đặt `MINIMAX_DATA_DIR` cho MiniMax Code, hãy đặt cả cho trình cài đặt. Skill nằm trong thư mục `skills/` của nó. `MAVIS_DATA_DIR` được dùng khi `MINIMAX_DATA_DIR` chưa đặt. Với hồ sơ tên `work`, dùng `MINIMAX_DATA_DIR=~/.minimax-work`.

Nếu thư mục cũ `~/.mavis` vẫn chứa dữ liệu của bạn còn `~/.minimax` trống, trình cài đặt sẽ dừng. Hãy mở ứng dụng desktop MiniMax Code một lần để nó chuyển dữ liệu, rồi cài lại. Nếu bạn chỉ dùng dòng lệnh, thêm `--path ~/.minimax/skills`. Cách này bỏ qua bước kiểm tra, nên nếu bạn cần các phiên cũ, hãy chắc chắn ứng dụng đã chuyển chúng trước.

Với công cụ này, `--link` sẽ sao chép tệp vì MiniMax Code không nạp tệp skill dạng liên kết. Sau khi cập nhật agent, hãy chạy `./scripts/convert.sh --tool mcode` rồi cài lại.

Để cài vào một dự án, dùng `--path`:

```bash
cd /your/project && /path/to/Agency-Agents/scripts/install.sh --tool mcode --path .minimax/skills
```

## Cài ít agent hơn

MiniMax Code cho mô hình biết tên của mọi skill đang bật, nhưng giới hạn dung lượng dành cho mô tả. Với toàn bộ đội hình, phần lớn agent chỉ được liệt kê bằng tên. Skill riêng của bạn và skill tích hợp sẵn của MiniMax Code cũng có thể mất mô tả, nhất là trong tuần đầu. Khi đó mô hình có ít căn cứ hơn để tự chọn skill. Chỉ cài những bộ phận bạn dùng sẽ tránh được phần lớn vấn đề này:

```bash
./scripts/install.sh --tool mcode --division engineering
```

Lệnh này không gỡ các skill bạn đã cài.

## Kích hoạt

Gõ `/` và tên agent. `/skills` liệt kê mọi skill và cho phép bật/tắt từng cái:

```
/agency-frontend-developer hãy review component React này
```
