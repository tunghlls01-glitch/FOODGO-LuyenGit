"""FR-10. Chạy bằng python main.py. Chỉ nhập và xuất dữ liệu ở giao diện."""

from dieu_phoi import DieuPhoi, chuan_hoa_ma_don
from do_hieu_nang import do_nhan_het
from lo_trinh import LoTrinh
from phi_giao import dinh_dang_tien, phi_giao


def in_menu():
    """Có sẵn. In một lần khi bắt đầu chương trình."""
    print("===== FOODGO - ĐIỀU PHỐI ĐƠN GIAO =====")
    print("1. Đơn mới")
    print("2. Nhận đơn")
    print("3. Huỷ đơn chờ")
    print("4. Xem hàng chờ")
    print("5. Thêm vào lộ trình")
    print("6. Xoá khỏi lộ trình")
    print("7. Hoàn tác")
    print("8. Làm lại")
    print("9. Tính phí giao")
    print("10. Đo hiệu năng")
    print("0. Thoát")


def main():
    dieu_phoi = DieuPhoi()
    lo_trinh = LoTrinh()
    in_menu()

    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        if lua_chon == "0":
            print("Tạm biệt!")
            break

        # Thay dòng tạm bên dưới bằng xử lý các chức năng 1–10 và lựa chọn sai.
        # Xem bảng FR-10 trong DE_BAI.txt để khớp từng thông báo và trường hợp lỗi.
        print("Chưa hoàn thiện FR-10.")  # HOAN_THIEN
        print()


if __name__ == "__main__":
    main()
