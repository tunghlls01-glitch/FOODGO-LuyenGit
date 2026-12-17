"""FR-03. Lộ trình của shipper và lịch sử thao tác.

Chuẩn hoá mã ở cả thao tác thêm và xoá. Bản ghi có dạng
('them', ma, vi_tri) hoặc ('xoa', ma, vi_tri), vị trí tính từ 0.
"""

from ctdl import LinkedStack
from dieu_phoi import chuan_hoa_ma_don


class LoTrinh:
    def __init__(self):
        self.ds_don = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def them_don(self, ma):
        """Thêm cuối, ghi lịch sử và xoá lịch sử làm lại.

        Nếu trùng, báo ValueError('Đơn đã có trong lộ trình') và giữ nguyên trạng thái.
        """
        raise NotImplementedError("FR-03: them_don")  # HOAN_THIEN

    def xoa_don(self, ma):
        """Xoá thành công thì ghi lịch sử, xoá lịch sử làm lại và trả True.

        Nếu mã hợp lệ nhưng không có trong lộ trình, trả False và giữ nguyên mọi thứ.
        """
        raise NotImplementedError("FR-03: xoa_don")  # HOAN_THIEN

    def hoan_tac(self):
        """Đảo thao tác mới nhất tại đúng vị trí, chuyển bản ghi sang _lam_lai.

        Trả mã đơn hoặc None khi không có thao tác để hoàn tác.
        """
        raise NotImplementedError("FR-03: hoan_tac")  # HOAN_THIEN

    def lam_lai(self):
        """Thực hiện lại thao tác, chuyển bản ghi về _lich_su. Trả mã đơn hoặc None."""
        raise NotImplementedError("FR-03: lam_lai")  # HOAN_THIEN
