# FOODGO · IT301 · Đề 2

Bộ luyện tập 90 phút dựng từ [đề bài bạn cung cấp](DE_BAI.txt). Đề chỉ mô tả ba hàm `ai_*`, menu và test công khai. Các phần này được mô phỏng để bạn luyện tập. Khi có bộ chính thức, hãy dùng tên hàm, mã có sẵn và test của giảng viên.

## Bắt đầu trong PowerShell

Mở thư mục **FOODGO** trong trình soạn thảo. Dùng Python 3.10 trở lên. Nếu đã có thư mục `.venv` trong FOODGO, chạy ngay hai lệnh sau.

```powershell
.\.venv\Scripts\python.exe -m pytest -q -k co_san
.\.venv\Scripts\python.exe main.py
```

Nếu dùng bản ZIP, giải nén trước rồi mở PowerShell trong thư mục chứa `main.py`. Tạo môi trường một lần bằng hai lệnh dưới đây rồi chạy lại hai lệnh trên.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
```

**Mốc ban đầu** — 4 test cho mã có sẵn phải đạt. Gõ `0` để thoát menu. Các lựa chọn khác tạm hiển thị thông báo chưa hoàn thiện FR-10. Chạy hết bộ test khi chưa làm bài sẽ thấy **18 failed, 4 passed**.

## Làm bài theo từng phần

Tìm `# HOAN_THIEN` trong các file Python. Thay **cả dòng** có dấu này bằng phần bạn viết, có thể viết nhiều dòng. Ví dụ, nếu còn dòng `raise NotImplementedError(...)` thì hàm vẫn báo chưa hoàn thiện. Giữ nguyên các phần có sẵn và tên hàm.

| Phút | Công việc | File |
|---|---|---|
| 0–25 | FR-01, FR-02, FR-03. Bắt đầu với hàng đợi, sau đó viết ngăn xếp trước khi làm lộ trình. | [ctdl.py](ctdl.py), [lo_trinh.py](lo_trinh.py) |
| 25–55 | FR-05 đến FR-10. Làm nghiệp vụ trước, kết nối menu sau. | [dieu_phoi.py](dieu_phoi.py), [phi_giao.py](phi_giao.py), [do_hieu_nang.py](do_hieu_nang.py), [main.py](main.py) |
| 55–75 | FR-04 và FR-11. Tự viết ít nhất 8 hàm test, thử ba hàm AI và hoàn thiện `loc_don_xong`. | [test_cua_toi.py](test_cua_toi.py), [ai_thong_ke.py](ai_thong_ke.py) |
| 75–90 | Hoàn thiện phân tích, nhật ký, kiểm tra bài nộp. | [PHAN_TICH.md](PHAN_TICH.md), [NHAT_KY_AI.md](NHAT_KY_AI.md) |

Ghi lại từng lỗi ngay khi gặp. Các dòng giữ chỗ của bộ khung chưa phải bằng chứng AI mắc lỗi. Với mỗi hàm `ai_*`, hãy thử ít nhất ba bộ dữ liệu, gồm rỗng, một phần tử và trùng lặp. Giữ bản gốc để đối chiếu, trình bày quyết định và bản sửa trong báo cáo.

## Chạy test trong lúc làm

```powershell
# Hàng đợi. Thay fr01 bằng fr02, fr03, fr05, ..., fr11 để lọc phần khác.
.\.venv\Scripts\python.exe -m pytest -q -k fr01

# Các test bạn tự viết ở FR-04
.\.venv\Scripts\python.exe -m pytest -q test_cua_toi.py

# Toàn bộ bài, rút gọn thông báo khi đang sửa lỗi
.\.venv\Scripts\python.exe -m pytest -q --tb=short
```

Khi Python của môi trường đã được kích hoạt, có thể dùng trực tiếp `python main.py` và `python -m pytest -q`. Nếu muốn kiểm tra mà không tạo cache, dùng `.\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider -q`.

[test_cong_khai.py](test_cong_khai.py) chỉ kiểm tra một số hành vi. Sau khi đạt cả 22 test mô phỏng, bạn vẫn cần tự kiểm tra độ phức tạp, đệ quy, ràng buộc cấu trúc dữ liệu, các trường hợp biên và bài phản biện. Số liệu trong test menu là giả lập. Hãy chạy chức năng 10 trên máy của bạn để lấy số liệu báo cáo.

## Quy tắc cần nhớ

- `LinkedQueue` và `LinkedStack` lưu dữ liệu bằng các nút liên kết. `to_list()` chỉ tạo danh sách để xem. Không dùng `dict` hoặc `set` làm bảng tra cứu nhanh.
- Kiểm tra mã trước, tiếp đến số liệu, cuối cùng mới xét trùng. Lỗi phải giữ nguyên trạng thái. Chỉ nhập và in trong `main.py`.
- Dùng `assert` và `try/except` khi viết test. Đối chiếu chính xác chuỗi thông báo với đề.
- Khi luyện nộp bài, đặt tên repository theo mẫu `[Tên Lớp]_IT301_MiniProject01` và loại `.venv`, `__pycache__`, `.pytest_cache` khỏi bài nộp.
