"""FR-01 và FR-02. Chỉ dùng các Node nối nhau để lưu dữ liệu."""


class Node:
    """Có sẵn. Một nút chứa giá trị và liên kết đến nút tiếp theo."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi FIFO. Khi rỗng, cả head và tail đều bằng None."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Xem giá trị đầu hàng, giữ nguyên hàng đợi."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Tạo bản sao các giá trị từ đầu tới cuối để xem."""
        ket_qua = []
        nut = self.head
        while nut is not None:
            ket_qua.append(nut.value)
            nut = nut.next
        return ket_qua

    def enqueue(self, value):
        """Thêm vào cuối trong O(1). Xét cả trường hợp hàng đang rỗng."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """Lấy và trả giá trị đầu trong O(1). Rỗng thì báo IndexError('hàng đợi rỗng')."""
        if self.head is None:
            raise IndexError('hàng đợi rỗng')
        gia_tri = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return gia_tri

    def size(self):
        """Trả về số phần tử trong O(1)."""
        return self._size
    
    def huy_don(self, value):
        """Xoá lần xuất hiện đầu tiên trong O(n). Trả True nếu xoá được, nếu không trả False."""
        nut_truoc = None
        nut_hien_tai = self.head

        while nut_hien_tai is not None and nut_hien_tai.value != value:
            nut_truoc = nut_hien_tai
            nut_hien_tai = nut_hien_tai.next

        if nut_hien_tai is None:
            return False
        if nut_truoc is None:
            self.head = nut_hien_tai.next
        else:
            nut_truoc.next = nut_hien_tai.next
        if nut_hien_tai is self.tail:
            self.tail = nut_truoc
            
class LinkedStack:
    """Ngăn xếp LIFO. head là đỉnh. Mọi thao tác dưới đây đều O(1)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đưa value lên đỉnh."""
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def pop(self):
        """Lấy và trả giá trị đỉnh. Rỗng thì báo IndexError('ngăn xếp rỗng')."""
        if self.head is None:
            raise IndexError('ngăn xếp rỗng')
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        return gia_tri

    def peek(self):
        """Xem giá trị đỉnh, giữ nguyên ngăn xếp. Lỗi khi rỗng giống pop()."""
        if self.head is None:
            raise IndexError('ngăn xếp rỗng')
        gia_tri = self.head.value
        return gia_tri
    def size(self):
        """Trả về số phần tử."""
        return self._size

    def clear(self):
        """Đưa ngăn xếp về trạng thái rỗng."""
        self.head = None
        self._size = 0
