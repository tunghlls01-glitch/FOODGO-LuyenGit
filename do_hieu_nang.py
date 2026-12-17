"""FR-09. So sánh thời gian lấy hết dữ liệu từ ba loại hàng đợi."""

from collections import deque
import timeit

from ctdl import LinkedQueue


def do_nhan_het(cac_n):
    """Với mỗi n, chuẩn bị đủ n phần tử cho từng cấu trúc trước khi đo.

    Đo list.pop(0), LinkedQueue.dequeue() và deque.popleft() bằng
    timeit.timeit(..., number=1). Đổi sang ms và làm tròn một chữ số thập phân.
    Trả về [(n, ms_list, ms_linked, ms_deque), ...] theo thứ tự đầu vào.
    """
    raise NotImplementedError("FR-09: do_nhan_het")  # HOAN_THIEN
