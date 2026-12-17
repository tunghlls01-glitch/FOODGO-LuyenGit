"""FR-11. Ba hàm ai_* dưới đây là mã AI mô phỏng để bạn phản biện.

Mỗi đơn là một dict có khoá 'ma' và 'trang_thai'. Các hàm phải giữ nguyên
dữ liệu đầu vào. Đọc docstring để xác định kết quả mong đợi trước khi chạy.
Giữ bản gốc làm bằng chứng và trình bày quyết định, bản sửa trong PHAN_TICH.md.
"""


def ai_dem_don_xong(cac_don):
    """Đếm số đơn có trạng thái 'xong'. Mỗi bản ghi được tính riêng, kể cả trùng mã."""
    dem = 0
    for don in cac_don:
        if don["trang_thai"] == "xong":
            dem += 1
    return dem


def ai_ma_khong_trung(cac_don):
    """Trả list các mã, mỗi mã chỉ xuất hiện một lần theo thứ tự gặp đầu tiên."""
    ket_qua = []
    for don in cac_don:
        ma = don["ma"]
        if not ket_qua or ket_qua[-1] != ma:
            ket_qua.append(ma)
    return ket_qua


def ai_ma_gan_day(cac_don):
    """Đầu vào từ cũ đến mới. Trả tối đa 4 mã cuối theo thứ tự đó, giữ cả mã trùng."""
    return [don["ma"] for don in cac_don[-4:]]


def loc_don_xong(cac_don):
    """Trả list mới chứa các đơn có trang_thai khác 'xong' trong O(n).

    Giữ nguyên thứ tự, không sửa list đầu vào hay các đơn trong đó.
    """
    raise NotImplementedError("FR-11: loc_don_xong")  # HOAN_THIEN
