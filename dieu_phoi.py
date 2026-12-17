"""FR-05 đến FR-07. Thao tác bị lỗi phải giữ nguyên mọi cấu trúc."""

from collections import deque
import re

from ctdl import LinkedQueue


def chuan_hoa_ma_don(ma_text):
    """Có sẵn. Trả mã dạng DH-01234 sau khi bỏ khoảng trắng hai đầu và viết hoa."""
    ma = ma_text.strip().upper()
    if re.fullmatch(r"DH-[0-9]{5}", ma) is None:
        raise ValueError("Mã đơn không hợp lệ")
    return ma


class DieuPhoi:
    def __init__(self):
        self.hang_hoa_toc = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=4)
        self.dem_lien_tiep = 0

    def don_moi(self, ma_text, han_text):
        """FR-05. Kiểm tra mã, hạn giao, rồi trùng mã trong cả hai hàng. O(n).

        Lỗi hạn giao: Hạn giao phải là số nguyên từ 1 đến 180 phút
        Lỗi trùng mã: Đơn đã có trong hàng chờ
        Trả ('hoa_toc', ma) nếu dưới 20 phút, ngược lại trả ('thuong', ma).
        """
        raise NotImplementedError("FR-05: don_moi")  # HOAN_THIEN

    def nhan_don(self):
        """FR-06. Trả mã đơn được nhận hoặc None nếu cả hai hàng rỗng. O(1).

        Ưu tiên hoả tốc. Sau ít nhất hai lượt hoả tốc liên tiếp, nếu có đơn
        thường đang chờ thì đến lượt đơn thường. Cập nhật bộ đếm và gan_day.
        """
        raise NotImplementedError("FR-06: nhan_don")  # HOAN_THIEN

    def huy_don_cho(self, ma_text):
        """FR-07. Tìm ở hàng hoả tốc trước rồi đến hàng thường. O(n).

        Trả mã đã chuẩn hoá, giữ nguyên dem_lien_tiep.
        Nếu tìm không thấy, báo ValueError('Không tìm thấy đơn trong hàng chờ').
        """
        raise NotImplementedError("FR-07: huy_don_cho")  # HOAN_THIEN
