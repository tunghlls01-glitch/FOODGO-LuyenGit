"""FR-08. Tính phí giao theo từng bậc quãng đường."""

# Có sẵn. Mỗi cặp gồm số km trong bậc và đơn giá. None là không giới hạn.
BANG_GIA = [(3, 5000), (5, 4000), (None, 3000)]


def dinh_dang_tien(so_tien):
    """Có sẵn. Ví dụ 41000 thành '41.000', chưa kèm ký hiệu tiền tệ."""
    return f"{so_tien:,}".replace(",", ".")


def phi_giao(km, bang_gia=BANG_GIA):
    """Trả tổng phí bằng đệ quy. Ví dụ 10 km hết 41.000đ.

    Không dùng for, while, comprehension, sum, map hoặc reduce.
    Lỗi dữ liệu: ValueError('Số km phải là số nguyên không âm').
    """
    raise NotImplementedError("FR-08: phi_giao")  # HOAN_THIEN
