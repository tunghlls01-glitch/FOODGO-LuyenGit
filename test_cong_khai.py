"""Test công khai mô phỏng cho bản luyện tập FOODGO.

Chạy riêng phần có sẵn bằng python -m pytest -q -k co_san.
Các test theo FR sẽ thất bại cho đến khi bạn hoàn thiện chức năng tương ứng.
Bộ này không chấm thay các test tự viết của FR-04 hay bài phản biện FR-11.
"""

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from unittest.mock import patch

import main
from ai_thong_ke import loc_don_xong
from ctdl import LinkedQueue, LinkedStack, Node
from dieu_phoi import DieuPhoi, chuan_hoa_ma_don
from do_hieu_nang import do_nhan_het
from lo_trinh import LoTrinh
from phi_giao import BANG_GIA, dinh_dang_tien, phi_giao


def _kiem_tra_loi_value(ham, thong_bao, *tham_so):
    try:
        ham(*tham_so)
    except ValueError as loi:
        assert str(loi) == thong_bao
    else:
        assert False, f"{ham.__name__}{tham_so} phải báo ValueError({thong_bao!r})"


def _chay_menu(*cac_dong):
    """Giả lập các dòng người dùng nhập và tự thêm lựa chọn thoát."""
    du_lieu = "\n".join((*cac_dong, "0")) + "\n"
    man_hinh = StringIO()
    with patch("sys.stdin", StringIO(du_lieu)), redirect_stdout(man_hinh):
        main.main()
    return man_hinh.getvalue()


def test_co_san_khoi_tao():
    nut = Node("DH-00001")
    assert nut.value == "DH-00001" and nut.next is None
    dp = DieuPhoi()
    assert dp.hang_hoa_toc.is_empty() and dp.hang_thuong.is_empty()
    assert dp.hang_hoa_toc.to_list() == []
    assert dp.dem_lien_tiep == 0 and dp.gan_day.maxlen == 4
    lt = LoTrinh()
    assert lt.ds_don == []
    assert lt._lich_su.is_empty() and lt._lam_lai.is_empty()


def test_co_san_chuan_hoa_ma():
    assert chuan_hoa_ma_don("  dh-01234 ") == "DH-01234"
    for ma in ("", "DH01234", "DH-1234", "DH-123456", "DH-1234a"):
        _kiem_tra_loi_value(chuan_hoa_ma_don, "Mã đơn không hợp lệ", ma)


def test_co_san_bang_gia_va_dinh_dang():
    assert BANG_GIA == [(3, 5000), (5, 4000), (None, 3000)]
    assert dinh_dang_tien(0) == "0"
    assert dinh_dang_tien(41000) == "41.000"
    assert dinh_dang_tien(1234567) == "1.234.567"


def test_co_san_menu_va_thoat():
    ket_qua = _chay_menu()
    assert ket_qua.startswith("===== FOODGO - ĐIỀU PHỐI ĐƠN GIAO =====\n")
    assert "Chọn chức năng (0-10): " in ket_qua
    assert ket_qua.rstrip().endswith("Tạm biệt!")


def test_fr01_thu_tu_fifo():
    hang = LinkedQueue()
    hang.enqueue("A")
    hang.enqueue("B")
    assert hang.size() == 2
    assert hang.peek() == "A"
    assert hang.dequeue() == "A"
    assert hang.to_list() == ["B"]
    assert hang.size() == 1


def test_fr01_huy_va_tiep_tuc_nhan():
    hang = LinkedQueue()
    for ma in ("A", "B", "C"):
        hang.enqueue(ma)
    assert hang.huy_don("B") is True
    assert hang.dequeue() == "A"
    assert hang.peek() == "C"


def test_fr02_thu_tu_lifo_va_clear():
    ngan = LinkedStack()
    ngan.push("A")
    ngan.push("B")
    assert ngan.peek() == "B" and ngan.size() == 2
    assert ngan.pop() == "B"
    assert ngan.peek() == "A"
    ngan.clear()
    assert ngan.is_empty() and ngan.size() == 0


def test_fr03_lich_su_them_va_xoa():
    lt = LoTrinh()
    lt.them_don(" dh-00001 ")
    lt.them_don("DH-00002")
    assert lt.ds_don == ["DH-00001", "DH-00002"]
    assert lt._lich_su.peek() == ("them", "DH-00002", 1)
    assert lt.xoa_don("dh-00001") is True
    assert lt._lich_su.peek() == ("xoa", "DH-00001", 0)
    assert lt.ds_don == ["DH-00002"]


def test_fr03_hoan_tac_va_lam_lai_thao_tac_them():
    lt = LoTrinh()
    lt.them_don("DH-00001")
    assert lt.hoan_tac() == "DH-00001"
    assert lt.ds_don == []
    assert lt.lam_lai() == "DH-00001"
    assert lt.ds_don == ["DH-00001"]


def test_fr05_phan_loai_theo_han():
    dp = DieuPhoi()
    assert dp.don_moi(" dh-00001 ", " 1 ") == ("hoa_toc", "DH-00001")
    assert dp.don_moi("DH-00002", "19") == ("hoa_toc", "DH-00002")
    assert dp.don_moi("DH-00003", "20") == ("thuong", "DH-00003")
    assert dp.don_moi("DH-00004", "180") == ("thuong", "DH-00004")
    assert dp.hang_hoa_toc.to_list() == ["DH-00001", "DH-00002"]
    assert dp.hang_thuong.to_list() == ["DH-00003", "DH-00004"]


def test_fr05_thu_tu_loi_va_trang_thai():
    dp = DieuPhoi()
    dp.don_moi("DH-00001", "15")
    _kiem_tra_loi_value(dp.don_moi, "Mã đơn không hợp lệ", "abc", "-1")
    loi_han = "Hạn giao phải là số nguyên từ 1 đến 180 phút"
    for han in ("", "abc", "2.5", "0", "-5", "181"):
        _kiem_tra_loi_value(dp.don_moi, loi_han, "DH-00001", han)
    _kiem_tra_loi_value(dp.don_moi, "Đơn đã có trong hàng chờ", " dh-00001 ", "25")
    assert dp.hang_hoa_toc.to_list() == ["DH-00001"]
    assert dp.hang_thuong.is_empty()


def test_fr06_hai_hoa_toc_mot_thuong_va_bon_ma_gan_day():
    dp = DieuPhoi()
    for i in range(1, 7):
        dp.don_moi(f"DH-{i:05d}", "10" if i <= 4 else "30")
    thu_tu = ["DH-00001", "DH-00002", "DH-00005", "DH-00003", "DH-00004", "DH-00006"]
    assert [dp.nhan_don() for _ in range(6)] == thu_tu
    assert dp.nhan_don() is None
    assert list(dp.gan_day) == thu_tu[-4:]
    assert dp.dem_lien_tiep == 0


def test_fr06_don_thuong_den_muon():
    dp = DieuPhoi()
    for i in range(1, 5):
        dp.don_moi(f"DH-{i:05d}", "10")
    for i in range(1, 4):
        assert dp.nhan_don() == f"DH-{i:05d}"
    assert dp.dem_lien_tiep == 3
    dp.don_moi("DH-00005", "20")
    assert dp.nhan_don() == "DH-00005"
    assert dp.nhan_don() == "DH-00004"


def test_fr07_huy_o_ca_hai_hang():
    dp = DieuPhoi()
    dp.don_moi("DH-00001", "10")
    dp.don_moi("DH-00002", "15")
    dp.don_moi("DH-00003", "20")
    dp.nhan_don()
    assert dp.huy_don_cho(" dh-00003 ") == "DH-00003"
    assert dp.huy_don_cho("DH-00002") == "DH-00002"
    _kiem_tra_loi_value(dp.huy_don_cho, "Mã đơn không hợp lệ", "abc")
    _kiem_tra_loi_value(dp.huy_don_cho, "Không tìm thấy đơn trong hàng chờ", "DH-00002")
    assert dp.dem_lien_tiep == 1
    assert list(dp.gan_day) == ["DH-00001"]
    assert dp.hang_hoa_toc.is_empty() and dp.hang_thuong.is_empty()


def test_fr08_cac_moc_phi():
    for km, phi in [(0, 0), (2, 10000), (3, 15000), (4, 19000), (8, 35000),
                    (10, 41000), (12, 47000)]:
        assert phi_giao(km) == phi, f"Sai mức phí tại {km} km"
    _kiem_tra_loi_value(phi_giao, "Số km phải là số nguyên không âm", -1)


def test_fr08_bang_gia_tuy_chon():
    bang_gia = [(2, 7000), (1, 5000), (None, 2000)]
    assert phi_giao(5, bang_gia) == 23000
    assert bang_gia == [(2, 7000), (1, 5000), (None, 2000)]


def test_fr09_ket_qua_do_nho():
    cac_n = [10, 40, 80]
    bang = do_nhan_het(cac_n)
    assert isinstance(bang, list)
    assert [dong[0] for dong in bang] == [10, 40, 80]
    for dong in bang:
        assert isinstance(dong, tuple) and len(dong) == 4
        for ms in dong[1:]:
            assert ms >= 0 and ms == round(ms, 1)


def test_fr10_dieu_phoi():
    ket_qua = _chay_menu("1", "dh-00001", "10", "1", "DH-00002", "30", "4",
                         "2", "3", "DH-00002", "4", "2")
    assert "Đã xếp DH-00001 vào hàng hoả tốc." in ket_qua
    assert "Đã xếp DH-00002 vào hàng thường." in ket_qua
    assert "Hoả tốc (1): DH-00001\nThường (1): DH-00002" in ket_qua
    assert "Giao đơn DH-00001 cho shipper." in ket_qua
    assert "Đã huỷ đơn DH-00002 khỏi hàng chờ." in ket_qua
    assert "Vừa nhận: DH-00001" in ket_qua
    assert "Không có đơn đang chờ." in ket_qua


def test_fr10_lo_trinh():
    ket_qua = _chay_menu("5", "abc", "5", "dh-00001", "5", "DH-00001",
                         "6", "DH-00002", "6", "DH-00001", "7", "8")
    assert "Lỗi: Mã đơn không hợp lệ" in ket_qua
    assert "Đã thêm DH-00001 vào lộ trình.\nLộ trình: DH-00001" in ket_qua
    assert "Lỗi: Đơn đã có trong lộ trình" in ket_qua
    assert "Lỗi: Không có đơn này trong lộ trình\nLộ trình: DH-00001" in ket_qua
    assert "Đã xoá DH-00001 khỏi lộ trình." in ket_qua
    assert "Đã hoàn tác thao tác của DH-00001.\nLộ trình: DH-00001" in ket_qua
    assert "Đã làm lại thao tác của DH-00001." in ket_qua
    assert ket_qua.count("Lộ trình:") == 5


def test_fr10_nhap_sai_roi_tinh_phi():
    ket_qua = _chay_menu("abc", "-5", "", "9", "", "9", "-5", "9", "abc", "9", "10")
    assert ket_qua.count("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.") == 3
    assert ket_qua.count("Lỗi: Số km phải là số nguyên không âm") == 3
    assert "Phí giao 10 km: 41.000đ" in ket_qua
    assert ket_qua.rstrip().endswith("Tạm biệt!")


def test_fr10_bang_hieu_nang():
    # Dùng số giả lập để kiểm tra định dạng, không dùng làm số liệu báo cáo.
    so_do = [(20000, 20.1, 3.2, 0.4), (40000, 80.3, 6.5, 0.8), (80000, 321.4, 13.2, 1.6)]
    with patch("main.do_nhan_het", return_value=so_do):
        ket_qua = _chay_menu("10")
    assert "n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)" in ket_qua
    for n, a, b, c in so_do:
        assert f"{n} | {a} | {b} | {c}" in ket_qua


def test_fr11_loc_don_xong():
    ban_dau = [
        {"ma": "DH-00001", "trang_thai": "cho"},
        {"ma": "DH-00002", "trang_thai": "xong"},
        {"ma": "DH-00003", "trang_thai": "xong"},
        {"ma": "DH-00004", "trang_thai": "dang_giao"},
    ]
    cac_don = deepcopy(ban_dau)
    ket_qua = loc_don_xong(cac_don)
    assert cac_don == ban_dau and ket_qua is not cac_don
    assert ket_qua == [ban_dau[0], ban_dau[3]]
    assert loc_don_xong([]) == []
