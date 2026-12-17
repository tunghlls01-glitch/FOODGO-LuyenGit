# FOODGO – Phân tích và kiểm chứng

Họ tên __________ · Lớp __________ · MSSV __________

## 1. Lựa chọn cấu trúc dữ liệu

Quy ước các biến chỉ kích thước đầu vào như n, k và b trước khi phân tích.

| Chức năng | Cấu trúc dữ liệu | Big-O | Vì sao chọn | Phương án đã loại và lý do |
|---|---|---|---|---|
| 1. Đơn mới | | | | |
| 2. Nhận đơn | | | | |
| 3. Huỷ đơn chờ | | | | |
| 4. Xem hàng chờ | | | | |
| 5. Thêm vào lộ trình | | | | |
| 6. Xoá khỏi lộ trình | | | | |
| 7. Hoàn tác | | | | |
| 8. Làm lại | | | | |
| 9. Tính phí giao | | | | |
| 10. Đo hiệu năng | | | | |

## 2. Độ phức tạp các phương thức chính

Ghi rõ trường hợp xấu nhất. Nếu gộp các phương thức, hãy tách những phương thức có chi phí khác nhau.

| Lớp hoặc mô-đun | Phương thức | Thời gian | Bộ nhớ phụ | Giải thích theo mã đã viết |
|---|---|---|---|---|
| LinkedQueue | enqueue, dequeue, peek, is_empty, size | | | |
| LinkedQueue | huy_don | | | |
| LinkedQueue | to_list | | | |
| LinkedStack | push, pop, peek, is_empty, size, clear | | | |
| LoTrinh | them_don | | | |
| LoTrinh | xoa_don | | | |
| LoTrinh | hoan_tac | | | |
| LoTrinh | lam_lai | | | |
| DieuPhoi | don_moi | | | |
| DieuPhoi | nhan_don | | | |
| DieuPhoi | huy_don_cho | | | |
| phi_giao | phi_giao | | | |
| do_hieu_nang | do_nhan_het, từng cấu trúc | | | |
| ai_thong_ke | loc_don_xong | | | |

## 3. Đo hiệu năng trên máy của tôi

Phiên bản Python __________ · Hệ điều hành __________ · Thời điểm đo __________

Chạy chức năng 10. Chép kết quả thực tế, kể cả khi số liệu khác dự đoán.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | | | |
| 40000 | | | |
| 80000 | | | |

| Tỉ số thời gian | list.pop(0) | LinkedQueue | deque |
|---|---:|---:|---:|
| 40000 / 20000 | | | |
| 80000 / 40000 | | | |

- Khi n tăng gấp đôi, thời gian của mỗi cách thay đổi thế nào?
- Giải thích bằng chi phí của một lần lấy và tổng chi phí khi lấy hết n phần tử.
- Số liệu nào lệch dự đoán? Nêu nguyên nhân có thể ảnh hưởng tới phép đo.

## 4. Phản biện ba hàm AI

Đọc docstring, dự đoán kết quả rồi mới chạy. Ghi cả dữ liệu đầu vào và kết quả thực tế. Bổ sung ca thử nếu ba ca đầu chưa đủ kết luận.

| Hàm | Trường hợp | Dữ liệu cụ thể | Mong đợi | Thực tế | Đúng / sai |
|---|---|---|---|---|---|
| ai_dem_don_xong | Rỗng | | | | |
| ai_dem_don_xong | Một phần tử | | | | |
| ai_dem_don_xong | Trùng lặp | | | | |
| ai_ma_khong_trung | Rỗng | | | | |
| ai_ma_khong_trung | Một phần tử | | | | |
| ai_ma_khong_trung | Trùng lặp | | | | |
| ai_ma_gan_day | Rỗng | | | | |
| ai_ma_gan_day | Một phần tử | | | | |
| ai_ma_gan_day | Trùng lặp | | | | |

| Hàm | Giữ / sửa / loại bỏ | Lý do và bằng chứng | Big-O |
|---|---|---|---|
| ai_dem_don_xong | | | |
| ai_ma_khong_trung | | | |
| ai_ma_gan_day | | | |

### Bằng chứng và bản sửa

Lặp mục này cho từng lỗi.

- Hàm và nguyên nhân lỗi __________
- Dữ liệu làm lộ lỗi __________
- Kết quả mong đợi và kết quả thực tế __________
- Mã đã sửa

```python
# Dán bản sửa đã kiểm chứng tại đây.
```

- Kết quả chạy lại với dữ liệu trên và các ca khác __________
